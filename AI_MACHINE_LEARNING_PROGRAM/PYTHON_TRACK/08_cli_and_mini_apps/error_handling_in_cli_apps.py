"""
===========================================================
  📘 LESSON 8.4: ERROR HANDLING IN CLI APPS
===========================================================
Week 8 · Day 4 · ~60 min · Intermediate
===========================================================

Learning Objectives:
  1. Design error handling strategies for CLI applications
  2. Map exceptions to user-friendly error messages
  3. Implement graceful degradation and recovery
  4. Use exit codes correctly (0 = success, 1+ = error)
  5. Log errors vs. display errors (different audiences)
  6. Handle KeyboardInterrupt and signals
"""

import sys
import os
import logging


# ─── 1. EXIT CODES ─────────────────────────────

print("=== Example 1: Exit code conventions ===")

class ExitCode:
    """Standard exit codes for CLI applications."""
    SUCCESS = 0
    GENERAL_ERROR = 1
    USAGE_ERROR = 2        # bad command-line args
    FILE_NOT_FOUND = 3
    PERMISSION_ERROR = 4
    NETWORK_ERROR = 5
    CONFIG_ERROR = 6
    
    @classmethod
    def describe(cls, code):
        names = {v: k for k, v in vars(cls).items()
                 if isinstance(v, int)}
        return names.get(code, "UNKNOWN")

# In a real app: sys.exit(ExitCode.FILE_NOT_FOUND)
for code in [0, 1, 2, 3, 4, 5, 6]:
    print(f"  Exit {code}: {ExitCode.describe(code)}")


# ─── 2. USER-FRIENDLY ERROR MESSAGES ───────────

print("\n=== Example 2: Exception → user message ===")

class CLIError(Exception):
    """Base error for CLI-displayable errors."""
    
    def __init__(self, message, hint=None, exit_code=1):
        super().__init__(message)
        self.hint = hint
        self.exit_code = exit_code
    
    def display(self):
        print(f"❌ Error: {self}")
        if self.hint:
            print(f"💡 Hint: {self.hint}")


class FileNotFoundCLI(CLIError):
    def __init__(self, path):
        super().__init__(
            f"File not found: {path}",
            hint=f"Check the path exists: ls {path}",
            exit_code=ExitCode.FILE_NOT_FOUND,
        )


class ConfigError(CLIError):
    def __init__(self, key, file=None):
        msg = f"Missing configuration: {key}"
        hint = f"Add '{key}' to {file}" if file else f"Set {key} in config"
        super().__init__(msg, hint=hint, exit_code=ExitCode.CONFIG_ERROR)


class PermissionCLI(CLIError):
    def __init__(self, path):
        super().__init__(
            f"Permission denied: {path}",
            hint=f"Try: chmod +r {path}",
            exit_code=ExitCode.PERMISSION_ERROR,
        )

# Demo
for err in [FileNotFoundCLI("/tmp/missing.txt"),
            ConfigError("API_KEY", "config.ini"),
            PermissionCLI("/etc/shadow")]:
    err.display()
    print()


# ─── 3. ERROR HANDLER WRAPPER ──────────────────

print("=== Example 3: Top-level error handler ===")

def cli_main(func):
    """Decorator that wraps a CLI main function with error handling."""
    
    def wrapper(*args, **kwargs):
        try:
            result = func(*args, **kwargs)
            return result if result is not None else ExitCode.SUCCESS
        
        except CLIError as e:
            e.display()
            return e.exit_code
        
        except KeyboardInterrupt:
            print("\n\n⚠️  Interrupted by user (Ctrl+C)")
            return 130  # Standard Unix: 128 + signal number
        
        except FileNotFoundError as e:
            print(f"❌ File not found: {e}")
            return ExitCode.FILE_NOT_FOUND
        
        except PermissionError as e:
            print(f"❌ Permission denied: {e}")
            return ExitCode.PERMISSION_ERROR
        
        except Exception as e:
            print(f"❌ Unexpected error: {type(e).__name__}: {e}")
            print("💡 This might be a bug. Please report it.")
            logging.exception("Unhandled exception in CLI")
            return ExitCode.GENERAL_ERROR
    
    return wrapper

# Usage
@cli_main
def process_file(path):
    """Simulate processing a file."""
    if path == "missing.txt":
        raise FileNotFoundCLI(path)
    if path == "secret.txt":
        raise PermissionCLI(path)
    print(f"  ✅ Processed: {path}")
    return ExitCode.SUCCESS

# Demo calls
for f in ["data.csv", "missing.txt", "secret.txt"]:
    exit_code = process_file(f)
    print(f"  → Exit code: {exit_code}\n")


# ─── 4. RETRY AND RECOVERY ─────────────────────

print("=== Example 4: Retry with backoff ===")

import time

def retry_operation(func, max_retries=3, delay=0.1, backoff=2.0,
                    exceptions=(Exception,)):
    """Retry a function with exponential backoff.
    
    Args:
        func: Callable to retry.
        max_retries: Max number of attempts.
        delay: Initial delay between retries (seconds).
        backoff: Multiplier for delay each retry.
        exceptions: Tuple of exception types to catch.
    """
    last_exception = None
    current_delay = delay
    
    for attempt in range(1, max_retries + 1):
        try:
            return func()
        except exceptions as e:
            last_exception = e
            if attempt < max_retries:
                print(f"  ⚠️  Attempt {attempt} failed: {e}")
                print(f"     Retrying in {current_delay:.1f}s...")
                time.sleep(current_delay)
                current_delay *= backoff
            else:
                print(f"  ❌ Attempt {attempt} failed: {e}")
    
    raise last_exception

# Demo
call_count = 0
def flaky_operation():
    global call_count
    call_count += 1
    if call_count < 3:
        raise ConnectionError(f"Connection refused (attempt {call_count})")
    return "Success!"

try:
    result = retry_operation(flaky_operation, max_retries=5, delay=0.01)
    print(f"  ✅ Result: {result}")
except ConnectionError as e:
    print(f"  ❌ All retries failed: {e}")


# ─── 5. LOGGING VS DISPLAY ─────────────────────

print("\n=== Example 5: Separate logging from display ===")

class CLIApp:
    """CLI app with separate user display and debug logging."""
    
    def __init__(self, name, debug=False):
        self.name = name
        self.debug = debug
        
        # Set up file/debug logging
        self.logger = logging.getLogger(name)
        self.logger.setLevel(logging.DEBUG if debug else logging.INFO)
        
        # Console handler (user-facing: WARNING+)
        console = logging.StreamHandler()
        console.setLevel(logging.WARNING)
        console.setFormatter(logging.Formatter("%(levelname)s: %(message)s"))
        
        # Would add file handler in production
        self.logger.addHandler(console)
    
    def info(self, msg):
        """Show info to user AND log it."""
        print(f"ℹ️  {msg}")
        self.logger.info(msg)
    
    def success(self, msg):
        print(f"✅ {msg}")
        self.logger.info(msg)
    
    def warn(self, msg):
        print(f"⚠️  {msg}")
        self.logger.warning(msg)
    
    def error(self, msg, exc=None):
        """Show error to user, log full traceback."""
        print(f"❌ {msg}")
        if exc:
            self.logger.error(msg, exc_info=exc)
        else:
            self.logger.error(msg)
    
    def debug_msg(self, msg):
        """Only log — don't show to user unless --debug."""
        if self.debug:
            print(f"🐛 {msg}")
        self.logger.debug(msg)

# Demo
app = CLIApp("demo", debug=True)
app.info("Starting operation...")
app.debug_msg("Connecting to database at localhost:5432")
app.success("Connected!")
app.warn("Slow query detected (>2s)")
app.error("Failed to write cache", exc=False)


# ─── 6. GRACEFUL SHUTDOWN ──────────────────────

print("\n=== Example 6: Graceful shutdown pattern ===")

import signal

class GracefulApp:
    """App that handles shutdown signals cleanly."""
    
    def __init__(self):
        self.running = False
        self.cleanup_handlers = []
    
    def on_cleanup(self, handler):
        """Register a cleanup handler."""
        self.cleanup_handlers.append(handler)
    
    def _handle_signal(self, signum, frame):
        """Handle termination signals."""
        sig_name = signal.Signals(signum).name
        print(f"\n⚠️  Received {sig_name}, shutting down gracefully...")
        self.running = False
    
    def start(self):
        """Start the app with signal handlers."""
        signal.signal(signal.SIGTERM, self._handle_signal)
        # Note: SIGINT is usually handled as KeyboardInterrupt
        self.running = True
    
    def shutdown(self):
        """Run all cleanup handlers."""
        print("🧹 Running cleanup...")
        for handler in self.cleanup_handlers:
            try:
                handler()
            except Exception as e:
                print(f"  ⚠️  Cleanup error: {e}")
        print("👋 Goodbye!")

# Demo
graceful = GracefulApp()
graceful.on_cleanup(lambda: print("  📁 Saving state..."))
graceful.on_cleanup(lambda: print("  🔌 Closing connections..."))
graceful.on_cleanup(lambda: print("  📝 Flushing logs..."))

graceful.start()
print("App started (simulating shutdown)...")
graceful.running = False
graceful.shutdown()


# ─── KEY TAKEAWAYS ──────────────────────────────
"""
📌 KEY TAKEAWAYS:
 • Use meaningful exit codes (0=success, 1+=specific errors)
 • Map internal exceptions to user-friendly CLIError messages
 • Wrap main() with a top-level error handler decorator
 • Retry with exponential backoff for transient failures
 • Separate user-facing output from debug logging
 • Handle SIGTERM/SIGINT for graceful shutdown
 • Always run cleanup handlers before exiting

Next: exercise_error_handling_in_cli_apps.py
"""
