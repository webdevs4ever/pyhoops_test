"""
NBA API Service
Handles fetching data from external NBA APIs

Currently using mock data for v1.0
Will be implemented in v1.5 with real API calls
"""

import requests
from typing import List, Dict, Optional


# TODO v1.5: Implement real API calls
def fetch_player_stats(player_id: str) -> Optional[Dict]:
    """
    Fetch player statistics from NBA API
    
    QUIZ CHALLENGE: Students complete the API call
    
    Args:
        player_id: NBA player ID
        
    Returns:
        Dictionary with player stats or None if failed
    """
    # Placeholder for v1.5
    # url = f"https://www.balldontlie.io/api/v1/players/{player_id}"
    # response = requests.get(url)
    # if response.status_code == 200:
    #     return response.json()
    # return None
    
    raise NotImplementedError("API integration coming in v1.5!")


def fetch_top_performers(limit: int = 5, stat: str = 'points') -> List[Dict]:
    """
    Fetch top performing players by a specific stat
    
    Args:
        limit: Number of players to return
        stat: Stat to rank by (points, rebounds, assists, etc.)
        
    Returns:
        List of player dictionaries
    """
    # Placeholder for v1.5
    raise NotImplementedError("API integration coming in v1.5!")


def fetch_game_log(player_id: str, num_games: int = 10) -> List[Dict]:
    """
    Fetch recent game logs for a player
    
    Args:
        player_id: NBA player ID
        num_games: Number of recent games to fetch
        
    Returns:
        List of game stat dictionaries
    """
    # Placeholder for v1.5
    raise NotImplementedError("API integration coming in v1.5!")


# Example of how API calls will look in v1.5:
"""
def fetch_player_stats_real(player_id: str) -> Optional[Dict]:
    '''Real implementation using balldontlie.io API'''
    
    base_url = "https://www.balldontlie.io/api/v1"
    
    try:
        # Fetch player info
        player_response = requests.get(
            f"{base_url}/players/{player_id}",
            timeout=10
        )
        
        if player_response.status_code != 200:
            return None
        
        player_data = player_response.json()
        
        # Fetch season averages
        stats_response = requests.get(
            f"{base_url}/season_averages",
            params={'player_ids[]': player_id},
            timeout=10
        )
        
        if stats_response.status_code == 200:
            player_data['season_stats'] = stats_response.json()
        
        return player_data
        
    except requests.RequestException as e:
        print(f"API Error: {e}")
        return None
"""
