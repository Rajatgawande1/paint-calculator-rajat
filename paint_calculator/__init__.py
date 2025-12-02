from flask import Flask

# Initialize the app
app = Flask(__name__, instance_relative_config=True)

# Load the config file. Use fully-qualified module path so it works when
# the package is executed as a module (e.g. `python -m paint_calculator.run`).
try:
	app.config.from_object('paint_calculator.config')
except Exception:
	# Fallback for environments that expect a top-level `config` module
	app.config.from_object('config')
