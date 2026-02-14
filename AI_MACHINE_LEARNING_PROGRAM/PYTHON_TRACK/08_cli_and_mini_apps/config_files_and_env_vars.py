"""
===========================================================
  📘 LESSON 8.3: CONFIG FILES & ENVIRONMENT VARIABLES
===========================================================
Week 8 · Day 3 · ~60 min · Intermediate
===========================================================

Learning Objectives:
  1. Read and write INI/TOML/JSON/YAML config files
  2. Use configparser for INI-style configs
  3. Access and manage environment variables
  4. Build a layered configuration system (defaults → file → env)
  5. Handle secrets safely (never hardcode!)
  6. Create .env file support
"""

import os
import json
import configparser
from pathlib import Path


# ─── 1. ENVIRONMENT VARIABLES ──────────────────

print("=== Example 1: Environment variables ===")

# Read env vars
home = os.environ.get("HOME", "/unknown")
path = os.environ.get("PATH", "")
print(f"HOME: {home}")
print(f"PATH entries: {len(path.split(os.pathsep))}")

# Use .get() with defaults — never crash on missing env vars
db_host = os.environ.get("DB_HOST", "localhost")
db_port = int(os.environ.get("DB_PORT", "5432"))
debug = os.environ.get("DEBUG", "false").lower() in ("true", "1", "yes")
print(f"DB: {db_host}:{db_port}, Debug: {debug}")

# Set env vars (current process only)
os.environ["APP_MODE"] = "development"
print(f"APP_MODE: {os.environ['APP_MODE']}")


# ─── 2. CONFIGPARSER (INI FILES) ───────────────

print("\n=== Example 2: configparser for INI files ===")

# Create a config in memory
config_text = """
[DEFAULT]
debug = false
log_level = INFO

[database]
host = localhost
port = 5432
name = myapp_db
user = admin

[server]
host = 0.0.0.0
port = 8080
workers = 4
debug = true

[email]
smtp_host = smtp.gmail.com
smtp_port = 587
use_tls = true
"""

config = configparser.ConfigParser()
config.read_string(config_text)

# Read values
print(f"DB Host: {config['database']['host']}")
print(f"DB Port: {config.getint('database', 'port')}")
print(f"Server Debug: {config.getboolean('server', 'debug')}")
print(f"Email TLS: {config.getboolean('email', 'use_tls')}")

# DEFAULT section provides fallback for all sections
print(f"DB Log Level (from DEFAULT): {config['database']['log_level']}")

# Iterate sections
print("\nAll sections:")
for section in config.sections():
    print(f"  [{section}]")
    for key, val in config[section].items():
        print(f"    {key} = {val}")


# ─── 3. JSON CONFIGURATION ─────────────────────

print("\n=== Example 3: JSON config files ===")

json_config = {
    "app": {
        "name": "MyApp",
        "version": "1.0.0",
        "debug": False,
    },
    "database": {
        "host": "localhost",
        "port": 5432,
        "credentials": {
            "user": "admin",
            "password_env": "DB_PASSWORD",  # Reference env var
        }
    },
    "logging": {
        "level": "INFO",
        "file": "app.log",
        "max_size_mb": 10,
    }
}

# Pretty print
print(json.dumps(json_config, indent=2))

# Access nested values safely
def get_nested(data, path, default=None):
    """Get a nested value using dot notation: 'database.host'."""
    keys = path.split(".")
    current = data
    for key in keys:
        if isinstance(current, dict) and key in current:
            current = current[key]
        else:
            return default
    return current

print(f"\napp.name: {get_nested(json_config, 'app.name')}")
print(f"database.port: {get_nested(json_config, 'database.port')}")
print(f"missing.key: {get_nested(json_config, 'missing.key', 'N/A')}")


# ─── 4. .env FILE SUPPORT ──────────────────────

print("\n=== Example 4: .env file parser ===")

def parse_dotenv(content):
    """Parse a .env file string into a dict.
    
    Supports:
      KEY=value
      KEY="quoted value"
      KEY='single quoted'
      # comments
      Empty lines
    """
    env = {}
    for line in content.splitlines():
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        if "=" not in line:
            continue
        key, _, value = line.partition("=")
        key = key.strip()
        value = value.strip()
        
        # Remove quotes
        if (value.startswith('"') and value.endswith('"')) or \
           (value.startswith("'") and value.endswith("'")):
            value = value[1:-1]
        
        env[key] = value
    return env


def load_dotenv(content, override=False):
    """Load .env content into os.environ."""
    env = parse_dotenv(content)
    for key, value in env.items():
        if override or key not in os.environ:
            os.environ[key] = value
    return env

# Demo
dotenv_content = """
# Application settings
APP_NAME=MyApp
APP_ENV="production"
SECRET_KEY='super-secret-key-123'
DATABASE_URL=postgres://user:pass@localhost/db

# Feature flags
ENABLE_CACHE=true
MAX_RETRIES=3
"""

env = parse_dotenv(dotenv_content)
for k, v in env.items():
    print(f"  {k} = {v}")


# ─── 5. LAYERED CONFIGURATION ──────────────────

print("\n=== Example 5: Layered config system ===")

class AppConfig:
    """Layered configuration: defaults → file → env → explicit.
    
    Higher layers override lower ones.
    """
    
    def __init__(self):
        self._layers = {}      # {layer_name: {key: value}}
        self._layer_order = []  # lowest → highest priority
    
    def add_layer(self, name, data):
        """Add a configuration layer."""
        self._layers[name] = dict(data)
        if name not in self._layer_order:
            self._layer_order.append(name)
    
    def get(self, key, default=None):
        """Get a config value, searching layers highest-first."""
        for layer_name in reversed(self._layer_order):
            layer = self._layers.get(layer_name, {})
            if key in layer:
                return layer[key]
        return default
    
    def get_int(self, key, default=0):
        val = self.get(key, default)
        return int(val)
    
    def get_bool(self, key, default=False):
        val = self.get(key, default)
        if isinstance(val, bool):
            return val
        return str(val).lower() in ("true", "1", "yes")
    
    def all(self):
        """Merge all layers and return final config."""
        merged = {}
        for layer_name in self._layer_order:
            merged.update(self._layers.get(layer_name, {}))
        return merged
    
    def show_layers(self):
        """Show where each key comes from."""
        final = self.all()
        for key in sorted(final):
            source = "?"
            for layer_name in reversed(self._layer_order):
                if key in self._layers.get(layer_name, {}):
                    source = layer_name
                    break
            print(f"  {key} = {final[key]}  (from: {source})")

# Build layered config
cfg = AppConfig()

cfg.add_layer("defaults", {
    "debug": False,
    "port": 8080,
    "host": "localhost",
    "log_level": "WARNING",
    "max_connections": 100,
})

cfg.add_layer("config_file", {
    "port": 9090,
    "log_level": "INFO",
    "db_host": "db.example.com",
})

cfg.add_layer("env_vars", {
    "debug": True,
    "log_level": "DEBUG",
})

print("Final config (with sources):")
cfg.show_layers()
print(f"\nPort: {cfg.get_int('port')}")
print(f"Debug: {cfg.get_bool('debug')}")


# ─── 6. SECRETS MANAGEMENT ─────────────────────

print("\n=== Example 6: Safe secrets handling ===")

class SecretManager:
    """Manages secrets from environment variables.
    
    Never stores secrets in config files or source code!
    """
    
    REQUIRED_SECRETS = ["SECRET_KEY", "DB_PASSWORD", "API_KEY"]
    
    def __init__(self, prefix="APP_"):
        self.prefix = prefix
        self._cache = {}
    
    def get_secret(self, name):
        """Get a secret from environment variables."""
        env_key = f"{self.prefix}{name}"
        value = os.environ.get(env_key)
        if value is None:
            raise ValueError(
                f"Required secret '{env_key}' not found in environment. "
                f"Set it with: export {env_key}=<value>"
            )
        return value
    
    def mask(self, value, show=4):
        """Mask a secret for safe display."""
        if len(value) <= show:
            return "*" * len(value)
        return "*" * (len(value) - show) + value[-show:]
    
    def check_secrets(self, required):
        """Check if all required secrets are set."""
        missing = []
        for name in required:
            env_key = f"{self.prefix}{name}"
            if env_key not in os.environ:
                missing.append(env_key)
        return missing

# Demo
os.environ["APP_SECRET_KEY"] = "my-super-secret-key-12345"
sm = SecretManager(prefix="APP_")
secret = sm.get_secret("SECRET_KEY")
print(f"Secret: {sm.mask(secret)}")

missing = sm.check_secrets(["SECRET_KEY", "DB_PASSWORD", "API_KEY"])
if missing:
    print(f"⚠️  Missing secrets: {missing}")


# ─── KEY TAKEAWAYS ──────────────────────────────
"""
📌 KEY TAKEAWAYS:
 • Use os.environ.get("KEY", default) — never crash on missing vars
 • configparser handles INI files; JSON for structured configs
 • .env files are parsed and loaded into the environment
 • Layer configs: defaults → file → env → CLI args (lowest → highest)
 • NEVER hardcode secrets — always use environment variables
 • Mask secrets in logs and display
 • get_nested() with dot-notation makes deep configs easy

Next: exercise_config_files_and_env_vars.py
"""
