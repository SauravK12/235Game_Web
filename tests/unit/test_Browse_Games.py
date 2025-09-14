
import games.browse.services as services
import pytest
from datetime import datetime



def test_get_number_of_games(repo_mock):
    # Call the function and assert the result
    result = services.get_number_of_games(repo_mock)
    assert result == 877

def test_get_games(repo_mock):
    # Call the function and assert the result
    result = services.get_games(repo_mock)
    assert result[0]['title'] == 'Xpand Rally'
    assert result[1]['title'] == "Call of Duty® 4: Modern Warfare®"



def test_get_games_by_genre(repo_mock):
    # Call the function with a specific genre and assert the result
    result = services.get_games(repo_mock, genre='Adventure')
    assert len(result) == 344
    assert result[0]['title'] == 'Nikopol: Secrets of the Immortals'



def test_number_games_by_genre(repo_mock):
    # Call the function with a specific genre and assert the result
    result = services.number_games_by_genre(repo_mock, genre='Action')
    assert result == 380


# Combine all test cases into a single pytest function
@pytest.mark.parametrize("sorting_order", ["Price", "Release Date", "Title"])
def test_get_sorted_games(repo_mock, sorting_order):
    games = services.get_games(repo_mock)
    sorted_games = services.get_sorted_games(games, sorting_order)

    if sorting_order == "Price":
        for index, element in enumerate(sorted_games[1:], start=1):
            assert sorted_games[index - 1]['price'] <= element['price']
    elif sorting_order == "Release Date":
        for index, element in enumerate(sorted_games[1:], start=1):
            assert datetime.strptime(sorted_games[index - 1]['date'], "%b %d, %Y") <= datetime.strptime(element['date'],
                                                                                                        "%b %d, %Y")
    elif sorting_order == "title":
        for index, element in enumerate(sorted_games[1:], start=1):
            assert sorted_games[index - 1]['title'].lower() <= element['title'].lower()

def test_get_unique_genres(repo_mock):
    # Call the function and assert the result
    result = services.get_unique_genre(repo_mock)

    for genre in result:
        assert result.count(genre) == 1

    assert len(result) == 24

def test_get_page(repo_mock):
    # Call the function with offset, number of games, genre, and order
    result = services.get_page(repo_mock, offset=0, num_of_games=1, genre=None, order='Title',query='call of duty'  ,search_option='title')
    assert len(result) == 1
    assert result[0]['title'] == 'Call of Duty® 4: Modern Warfare®'




def test_get_game_details(repo_mock):
    # Get the list of games
    games_list = services.get_games(repo_mock, None)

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
    assert dawn_of_the_falkonir_game['description'] =="Dawn of the Falkonir is an online cooperative action-adventure game with asymmetric combat and platforming that takes players through the mountains of Frostfall. Play as Aella, a spunky Falkonir, or Horu, the brave Falcon, as you work together to explore a mountain devastated by wild magic and plagued by nightmarish wraiths to put an end to the corruption. On the continent of Myrelin lies a village to the Northwest known as Frostfall. It is here the kingdom, Kingstone, trains the most elite scout units Myrelin has ever seen, the Falkonirs. It is the Falkonir's sworn duty to watch over the lands to protect the kingdom from any encroaching armies or outbursts of wild magic and monsters. On a day like any ordinary, Aella begins training with her falcon, Horu, and her mentor. When suddenly the ground trembles and shakes, and a thunderous crack pierces through the air revealing that Mount Bohlgast has unleashed its stored nightmares. Wraiths begin to manifest and envelop everything in their surroundings. With Aella barely saved by Horu's newfound strength, it is up to the two of them to end whatever wild magic is plaguing their people."