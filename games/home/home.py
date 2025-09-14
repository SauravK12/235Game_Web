from flask import Blueprint, render_template

# Create the blueprint
home_blueprint = Blueprint('home_bp', __name__)


# Define the route using the route decorator
@home_blueprint.route('/', methods=['GET'])
def browse_home():
    return render_template('home.html')
