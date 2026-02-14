"""
===========================================================
✏️  EXERCISE 8.3: CONFIG FILES & ENVIRONMENT VARIABLES
===========================================================
Week 8 | Practice | 5 Tasks
Ref: config_files_and_env_vars.py
===========================================================
"""

import os
import json
import configparser

# ─────────────────────────────────────────────
# TASK 1 — Layered Config Manager
# ─────────────────────────────────────────────
# Write ConfigManager that loads config from multiple sources
# in priority order: defaults → file_data → env_vars → overrides
#
#   cfg = ConfigManager(defaults={"port": 8080, "debug": False})
#   cfg.load_dict({"port": 9090, "host": "0.0.0.0"})
#   cfg.load_env(prefix="APP_")  # reads APP_PORT, APP_DEBUG, etc.
#   cfg.set("debug", True)       # explicit override
#   cfg.get("port")              # → from highest priority source
#   cfg.get("missing", "default")
#   cfg.to_dict()                # merged dict
# ─────────────────────────────────────────────

# YOUR CODE HERE


# ── Test ──
try:
    os.environ["TEST_PORT"] = "3000"
    os.environ["TEST_DEBUG"] = "true"
    
    cfg = ConfigManager(defaults={"port": 8080, "debug": False, "host": "localhost"})
    cfg.load_dict({"port": 9090, "name": "MyApp"})
    cfg.load_env(prefix="TEST_")
    cfg.set("host", "0.0.0.0")
    
    assert cfg.get("host") == "0.0.0.0"  # explicit override
    assert cfg.get("port") == "3000"      # from env
    assert cfg.get("name") == "MyApp"     # from dict
    assert cfg.get("missing", "default") == "default"
    
    d = cfg.to_dict()
    assert "port" in d
    assert "host" in d
    
    # cleanup
    del os.environ["TEST_PORT"]
    del os.environ["TEST_DEBUG"]
    
    print("✅ Task 1 passed!")
except Exception as e:
    print(f"❌ Task 1 failed: {e}")


# ─────────────────────────────────────────────
# TASK 2 — .env File Parser (Advanced)
# ─────────────────────────────────────────────
# Write parse_env_file(content) → dict
# Support:
#   KEY=value
#   KEY="quoted value with spaces"
#   KEY='single quoted'
#   KEY=value  # inline comment
#   export KEY=value
#   Multi-line: KEY="line1\nline2"
#   Variable expansion: KEY2=${KEY1}/path
#   Skip blank lines and comments
# ─────────────────────────────────────────────

# YOUR CODE HERE


# ── Test ──
try:
    env_content = """
# Database config
DB_HOST=localhost
DB_PORT=5432
DB_NAME="my_database"
DB_USER='admin'

# App settings
export APP_NAME=MyApp
APP_DEBUG=true  # enable debug
APP_URL=${DB_HOST}:${DB_PORT}

SECRET_KEY="super secret key"
"""
    result = parse_env_file(env_content)
    assert result["DB_HOST"] == "localhost"
    assert result["DB_PORT"] == "5432"
    assert result["DB_NAME"] == "my_database"
    assert result["DB_USER"] == "admin"
    assert result["APP_NAME"] == "MyApp"
    assert result["SECRET_KEY"] == "super secret key"
    # Variable expansion
    assert "localhost" in result.get("APP_URL", "")
    
    print("✅ Task 2 passed!")
except Exception as e:
    print(f"❌ Task 2 failed: {e}")


# ─────────────────────────────────────────────
# TASK 3 — INI Config Builder
# ─────────────────────────────────────────────
# Write INIBuilder with fluent interface:
#   builder = INIBuilder()
#   builder.section("database") \
#          .set("host", "localhost") \
#          .set("port", "5432") \
#          .section("server") \
#          .set("debug", "true")
#   
#   text = builder.to_string()   # valid INI format
#   data = builder.to_dict()     # nested dict
# ─────────────────────────────────────────────

# YOUR CODE HERE


# ── Test ──
try:
    builder = INIBuilder()
    builder.section("database") \
           .set("host", "localhost") \
           .set("port", "5432") \
           .section("server") \
           .set("debug", "true") \
           .set("port", "8080")
    
    text = builder.to_string()
    assert "[database]" in text
    assert "[server]" in text
    assert "host = localhost" in text or "host=localhost" in text
    
    data = builder.to_dict()
    assert data["database"]["host"] == "localhost"
    assert data["server"]["debug"] == "true"
    
    print("✅ Task 3 passed!")
except Exception as e:
    print(f"❌ Task 3 failed: {e}")


# ─────────────────────────────────────────────
# TASK 4 — Config Validator
# ─────────────────────────────────────────────
# Write ConfigValidator that validates a config dict against
# a schema:
#   schema = {
#       "port": {"type": int, "required": True, "min": 1, "max": 65535},
#       "host": {"type": str, "required": True},
#       "debug": {"type": bool, "default": False},
#       "workers": {"type": int, "default": 4, "min": 1},
#   }
#   validator = ConfigValidator(schema)
#   valid, errors, config = validator.validate({"port": 8080, "host": "localhost"})
#   # config has defaults filled in
# ─────────────────────────────────────────────

# YOUR CODE HERE


# ── Test ──
try:
    schema = {
        "port": {"type": int, "required": True, "min": 1, "max": 65535},
        "host": {"type": str, "required": True},
        "debug": {"type": bool, "default": False},
        "workers": {"type": int, "default": 4, "min": 1},
    }
    
    validator = ConfigValidator(schema)
    
    # Valid config
    valid, errors, config = validator.validate({"port": 8080, "host": "localhost"})
    assert valid == True
    assert len(errors) == 0
    assert config["debug"] == False   # default
    assert config["workers"] == 4     # default
    
    # Missing required field
    valid, errors, config = validator.validate({"port": 8080})
    assert valid == False
    assert any("host" in e for e in errors)
    
    # Invalid type
    valid, errors, config = validator.validate({"port": "abc", "host": "localhost"})
    assert valid == False
    
    # Out of range
    valid, errors, config = validator.validate({"port": 99999, "host": "localhost"})
    assert valid == False
    
    print("✅ Task 4 passed!")
except Exception as e:
    print(f"❌ Task 4 failed: {e}")


# ─────────────────────────────────────────────
# TASK 5 — Secrets Vault
# ─────────────────────────────────────────────
# Write SecretVault that:
#   vault = SecretVault()
#   vault.store("api_key", "sk-12345")
#   vault.get("api_key")  → "sk-12345"
#   vault.mask("api_key") → "sk-*****"
#   vault.list_keys()     → ["api_key"]
#   vault.rotate("api_key", "sk-99999")  → stores new, keeps old
#   vault.history("api_key") → [("sk-12345", timestamp), ...]
#   vault.delete("api_key")
#   vault.export_masked() → {"api_key": "sk-*****"}
# ─────────────────────────────────────────────

from datetime import datetime

# YOUR CODE HERE


# ── Test ──
try:
    vault = SecretVault()
    vault.store("api_key", "sk-12345abcdef")
    vault.store("db_pass", "supersecret")
    
    assert vault.get("api_key") == "sk-12345abcdef"
    
    masked = vault.mask("api_key")
    assert "12345" not in masked  # should be masked
    assert masked.endswith("cdef") or "*" in masked
    
    assert "api_key" in vault.list_keys()
    assert "db_pass" in vault.list_keys()
    
    vault.rotate("api_key", "sk-newkey99999")
    assert vault.get("api_key") == "sk-newkey99999"
    
    history = vault.history("api_key")
    assert len(history) >= 2  # original + rotated
    
    vault.delete("db_pass")
    assert "db_pass" not in vault.list_keys()
    
    exported = vault.export_masked()
    assert "api_key" in exported
    assert "sk-newkey99999" not in str(exported)  # masked
    
    print("✅ Task 5 passed!")
except Exception as e:
    print(f"❌ Task 5 failed: {e}")
