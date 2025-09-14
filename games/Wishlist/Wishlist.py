from flask import Blueprint, render_template, request, url_for, session, flash, redirect

import games.adapters.datareader.repository as repo
from games.Wishlist import services

from wtforms import TextAreaField, IntegerField, SubmitField
from wtforms.validators import DataRequired, NumberRange
from flask_wtf import FlaskForm



Wishlist_blueprint = Blueprint("wishlist_bp", __name__)


@Wishlist_blueprint.route("/wishlist", methods=["GET", "POST"])
def view_wishlist():
    username = session.get('username')


    if username:
        # Retrieve the user's wishlist
        wishlist = services.get_user_wishlist(repo.repo_instance, username)
        remove_game_form = RemoveGameForm()  # Create an instance of RemoveGameForm

        if remove_game_form.validate_on_submit():
            game_id_to_remove = remove_game_form.game_id.data
            try:
                # Call your service to remove the game from the wishlist
                services.remove_favourite_game(repo.repo_instance, username, game_id_to_remove)
                flash('Game removed from wishlist successfully', 'success')
                return redirect(url_for('wishlist_bp.view_wishlist'))
            except Exception as e:
                flash('Error removing game from wishlist', 'error')

        return render_template('wishlist.html', wishlist=wishlist, remove_game_form=remove_game_form)
    else:
        flash('Please log in to manage your wishlist.', 'error')
        return redirect(url_for('authentication_bp.login'))


class RemoveGameForm(FlaskForm):
    game_id = IntegerField('Game ID to Remove', validators=[DataRequired()])
    remove = SubmitField('Remove Game')