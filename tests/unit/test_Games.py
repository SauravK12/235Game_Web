import games.Games.services as services
from games.domainmodel.model import User, Game
import games.browse.services as Services
from datetime import datetime


def test_get_game_details(repo_mock):
    # Get the list of games
    games_list = Services.get_games(repo_mock, None)

    # Find the game "Dawn of the Falkonir" in the list (assuming game titles are unique)
    dawn_of_the_falkonir_game = None
    for game in games_list:
        if game['title'] == "Dawn of the Falkonir":
            dawn_of_the_falkonir_game = game
            break

    # Check if the game "Dawn of the Falkonir" was found
    assert dawn_of_the_falkonir_game is not None

    # Verify the details of the game
    assert dawn_of_the_falkonir_game['price'] == 0
    assert dawn_of_the_falkonir_game['date'] == 'May 5, 2021'
    assert dawn_of_the_falkonir_game['publisher'].publisher_name == "Fowl Play Studios"
    assert dawn_of_the_falkonir_game[
               'description'] == "Dawn of the Falkonir is an online cooperative action-adventure game with asymmetric combat and platforming that takes players through the mountains of Frostfall. Play as Aella, a spunky Falkonir, or Horu, the brave Falcon, as you work together to explore a mountain devastated by wild magic and plagued by nightmarish wraiths to put an end to the corruption. On the continent of Myrelin lies a village to the Northwest known as Frostfall. It is here the kingdom, Kingstone, trains the most elite scout units Myrelin has ever seen, the Falkonirs. It is the Falkonir's sworn duty to watch over the lands to protect the kingdom from any encroaching armies or outbursts of wild magic and monsters. On a day like any ordinary, Aella begins training with her falcon, Horu, and her mentor. When suddenly the ground trembles and shakes, and a thunderous crack pierces through the air revealing that Mount Bohlgast has unleashed its stored nightmares. Wraiths begin to manifest and envelop everything in their surroundings. With Aella barely saved by Horu's newfound strength, it is up to the two of them to end whatever wild magic is plaguing their people."


def test_review_and_average_rating(repo_mock):
    repo_mock.add_user(User("bruce", "Password123"))
    services.add_review(855010, "Best game of all time", 5, "bruce", datetime.now(), repo_mock)
    assert services.get_average_rating(
        services.get_game_by_id(repo_mock, 855010)
    ) == 5
