from games.browse import services
from math import ceil


from flask import Blueprint, render_template, request,url_for,  jsonify

import games.adapters.datareader.repository as repo

browse_blueprint = Blueprint("games_bp", __name__)


# Define the route and method for browsing games
@browse_blueprint.route("/browse_games", methods=['GET'])
def browse_games():
    # Set the number of games to display per page
    games_per_page = 45

    # Get the genre and order filter values from the request
    genre = request.args.get('genre')
    order = request.args.get('order')

    # Try to extract the page number from the request or default to page 1 if invalid
    try:
        page = int(request.args.get('page')) if request.args.get('page') else 1
    except ValueError:
        page = 1

    # Calculate the total number of games based on the selected genre
    num_games = services.number_games_by_genre(repo.repo_instance, genre)

    # Calculate the total number of pages needed for pagination
    num_pages = ceil(num_games / games_per_page)

    # Ensure that the page number is within valid bounds
    if page <1:
        page = 1
    elif page > num_pages:
        page = num_pages

    # Get the search query and search option from the request
    query = request.args.get('query', '').strip()
    search_option = request.args.get('search_option')

    # Check if a search query is provided; if not, fetch games for the specified page
    if query:
        games = services.search_games(repo.repo_instance, query, search_option)
        num_games = len(games)
    else:
        games = services.get_page(repo.repo_instance, int(page) - 1, games_per_page, genre, order,query,search_option)

    # Get the unique genres for display
    unique_genres = services.get_unique_genre(repo.repo_instance)

    # Render the HTML template with the retrieved data
    return render_template(
        'Browse_games.html',
        title='Browse Games',
        games=games,
        num_games=num_games,
        num_pages=num_pages,
        page=int(page),
        genre=genre,
        order=order,
        genres=unique_genres,
        query=query,
        search_option=search_option,
    )




