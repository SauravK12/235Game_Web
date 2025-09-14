
from games.Games import services

from flask import Blueprint, render_template, request, url_for, session, flash, redirect

import games.adapters.datareader.repository as repo

from flask_wtf import FlaskForm
from wtforms import TextAreaField, IntegerField, SubmitField
from wtforms.validators import DataRequired, NumberRange
from datetime import datetime

from games.domainmodel.model import Review

Games_blueprint = Blueprint("Games_bp", __name__)


@Games_blueprint.route("/game/<int:game_id>", methods=["GET", "POST"])
def game_details(game_id):
    game = services.get_game_by_id(repo.repo_instance, int(game_id))
    genres = services.get_genres_by_game(game)
    average_rating = services.get_average_rating(game)
    timestamp = datetime.today()
    # Get the username from the session
    username = session.get('username')

    review_form = ReviewForm()  # Create an instance of the ReviewForm
    wishlist_form = WishlistForm()  # Create an instance of the WishlistForm

    if review_form.validate_on_submit():  # Check if the form is submitted and valid
        comment = review_form.review.data
        rating = review_form.rating.data

        if username:
            services.add_review(game_id, comment, rating, username, timestamp,repo.repo_instance)
            flash('Review submitted successfully', 'success')  # Optionally, show a success message
        else:
            flash('Please log in to write a review.', 'error')  # Flash an error message

        # Redirect to the same game details page after adding the review
        return redirect(url_for('Games_bp.game_details', game_id=game_id))

    if wishlist_form.validate_on_submit():  # Check if the wishlist form is submitted

        if username:
            services.add_favourite_game(repo.repo_instance, username, game_id)
            flash('Game added to your wishlist successfully', 'success')
        else:
            flash('Please log in to add games to your wishlist.', 'error')

        # Redirect back to the game details page
        return redirect(url_for('Games_bp.game_details', game_id=game_id))

    return render_template(
        'gameDescription.html',
        game=game,
        genres=genres,
        username=username,
        game_id=game_id,
        review_form=review_form,
        average_rating=average_rating,
        wishlist_form=wishlist_form  # Pass the wishlist form to the template
    )

class ReviewForm(FlaskForm):
    rating = IntegerField('Rating (0-5)', validators=[DataRequired(), NumberRange(min=0, max=5)])
    review = TextAreaField('Review', validators=[DataRequired()])
    submit = SubmitField('Submit Review')


class WishlistForm(FlaskForm):
    submit = SubmitField('Add to Wishlist')