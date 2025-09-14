from flask import Blueprint, render_template, url_for, session, flash, redirect

from games.profile import services
import games.adapters.datareader.repository as repo

profile_blueprint = Blueprint("profile_bp", __name__)


@profile_blueprint.route("/profile", methods=["GET"])
def get_profile():
    username = session.get('username')

    if username:
        # Get the user's wishlist using the services
        wishlist = services.get_user_wishlist(repo.repo_instance, username)

        # You can also get other user details using your repo if needed
        user = services.get_user(repo.repo_instance, username)

        # Render the user's profile page with wishlist and other details
        return render_template('profile.html', username=username, wishlist=wishlist, user=user)
    else:
        flash('Please log in to manage your wishlist.', 'error')
        return redirect(url_for('authentication_bp.login'))
