"""
Player Routes
Handles all player-related API endpoints

STATIC MODE ACTIVE: These routes are not called by the frontend right now.
The player data below was copied to frontend/src/data/players.js.

Before re-enabling Flask, review:
  1. HARDCODED_PLAYERS — still in sync with players.js? Decide which is the source of truth.
  2. get_all_players() returns a TRIMMED summary (last_10_preview, not last_10_games).
     Landing.jsx currently receives the full object from JS — the Flask version behaves differently.
  3. get_player_detail() — good candidate for your first refactor exercise (see the TODO inside).
  4. The commented-out /top-performers route at the bottom — that's your v1.5 entry point.
"""

from flask import Blueprint, jsonify, request

players_bp = Blueprint('players', __name__)

# Hardcoded player data for v1.0
# TODO v1.5: Replace with database or live API calls
HARDCODED_PLAYERS = [
    {
        'id': 'lebron-james',
        'name': 'LeBron James',
        'jersey': 23,
        'team': 'Los Angeles Lakers',
        'position': 'Forward',
        'initials': 'LJ',
        'last_10_games': [
            {'opponent': 'vs GSW', 'points': 30.2, 'rebounds': 7.9, 'assists': 10.2, 'steals': 1.5, 'blocks': 0.8, 'fg_pct': 52.3, 'three_pct': 38.5},
            {'opponent': '@ PHX', 'points': 28.5, 'rebounds': 6.8, 'assists': 9.0, 'steals': 1.2, 'blocks': 1.1, 'fg_pct': 48.9, 'three_pct': 35.2},
            {'opponent': 'vs BOS', 'points': 25.3, 'rebounds': 7.2, 'assists': 8.1, 'steals': 1.8, 'blocks': 0.5, 'fg_pct': 45.6, 'three_pct': 33.3},
            {'opponent': '@ MIA', 'points': 22.1, 'rebounds': 8.3, 'assists': 7.5, 'steals': 1.0, 'blocks': 0.9, 'fg_pct': 44.2, 'three_pct': 30.0},
            {'opponent': 'vs DEN', 'points': 27.8, 'rebounds': 7.5, 'assists': 8.9, 'steals': 1.3, 'blocks': 0.7, 'fg_pct': 50.1, 'three_pct': 36.8},
            {'opponent': '@ LAC', 'points': 24.6, 'rebounds': 6.9, 'assists': 9.5, 'steals': 1.1, 'blocks': 0.6, 'fg_pct': 47.3, 'three_pct': 34.1},
            {'opponent': 'vs SAC', 'points': 29.3, 'rebounds': 8.1, 'assists': 10.8, 'steals': 1.6, 'blocks': 1.0, 'fg_pct': 51.8, 'three_pct': 39.2},
            {'opponent': '@ UTA', 'points': 26.5, 'rebounds': 7.3, 'assists': 8.3, 'steals': 1.4, 'blocks': 0.8, 'fg_pct': 49.5, 'three_pct': 37.5},
            {'opponent': 'vs DAL', 'points': 31.2, 'rebounds': 8.5, 'assists': 11.2, 'steals': 1.7, 'blocks': 1.2, 'fg_pct': 54.2, 'three_pct': 40.0},
            {'opponent': '@ POR', 'points': 23.9, 'rebounds': 6.5, 'assists': 7.8, 'steals': 0.9, 'blocks': 0.4, 'fg_pct': 43.8, 'three_pct': 32.5},
        ],
        'season_average': {
            'points': 26.9,
            'rebounds': 7.5,
            'assists': 9.1,
            'steals': 1.3,
            'blocks': 0.8,
            'fg_pct': 48.7,
            'three_pct': 36.0
        }
    },
    {
        'id': 'stephen-curry',
        'name': 'Stephen Curry',
        'jersey': 30,
        'team': 'Golden State Warriors',
        'position': 'Guard',
        'initials': 'SC',
        'last_10_games': [
            {'opponent': 'vs LAL', 'points': 29.3, 'rebounds': 5.0, 'assists': 7.1, 'steals': 1.2, 'blocks': 0.3, 'fg_pct': 47.5, 'three_pct': 42.1},
            {'opponent': '@ DEN', 'points': 31.2, 'rebounds': 5.1, 'assists': 6.8, 'steals': 1.5, 'blocks': 0.2, 'fg_pct': 50.3, 'three_pct': 45.0},
            {'opponent': 'vs PHX', 'points': 24.5, 'rebounds': 4.2, 'assists': 4.9, 'steals': 0.8, 'blocks': 0.1, 'fg_pct': 43.2, 'three_pct': 38.5},
            {'opponent': '@ SAC', 'points': 27.8, 'rebounds': 4.5, 'assists': 5.2, 'steals': 1.1, 'blocks': 0.2, 'fg_pct': 46.8, 'three_pct': 40.2},
            {'opponent': 'vs MEM', 'points': 33.1, 'rebounds': 5.8, 'assists': 8.2, 'steals': 1.6, 'blocks': 0.4, 'fg_pct': 52.1, 'three_pct': 48.3},
            {'opponent': '@ MIN', 'points': 26.4, 'rebounds': 4.3, 'assists': 5.9, 'steals': 1.0, 'blocks': 0.1, 'fg_pct': 44.5, 'three_pct': 39.1},
            {'opponent': 'vs DAL', 'points': 28.9, 'rebounds': 5.2, 'assists': 6.7, 'steals': 1.3, 'blocks': 0.3, 'fg_pct': 48.9, 'three_pct': 43.8},
            {'opponent': '@ OKC', 'points': 25.7, 'rebounds': 4.6, 'assists': 5.4, 'steals': 0.9, 'blocks': 0.2, 'fg_pct': 45.1, 'three_pct': 41.2},
            {'opponent': 'vs NOP', 'points': 30.5, 'rebounds': 5.5, 'assists': 7.5, 'steals': 1.4, 'blocks': 0.3, 'fg_pct': 51.2, 'three_pct': 46.7},
            {'opponent': '@ POR', 'points': 27.2, 'rebounds': 4.8, 'assists': 6.1, 'steals': 1.2, 'blocks': 0.2, 'fg_pct': 46.3, 'three_pct': 40.5},
        ],
        'season_average': {
            'points': 28.5,
            'rebounds': 4.9,
            'assists': 6.4,
            'steals': 1.2,
            'blocks': 0.2,
            'fg_pct': 47.6,
            'three_pct': 42.5
        }
    },
    {
        'id': 'kevin-durant',
        'name': 'Kevin Durant',
        'jersey': 35,
        'team': 'Phoenix Suns',
        'position': 'Forward',
        'initials': 'KD',
        'last_10_games': [
            {'opponent': 'vs LAL', 'points': 28.9, 'rebounds': 7.1, 'assists': 6.2, 'steals': 1.0, 'blocks': 1.5, 'fg_pct': 51.2, 'three_pct': 38.9},
            {'opponent': '@ GSW', 'points': 30.1, 'rebounds': 7.2, 'assists': 4.5, 'steals': 0.8, 'blocks': 1.8, 'fg_pct': 53.4, 'three_pct': 41.2},
            {'opponent': 'vs DEN', 'points': 23.8, 'rebounds': 6.5, 'assists': 5.8, 'steals': 1.2, 'blocks': 1.2, 'fg_pct': 47.6, 'three_pct': 35.5},
            {'opponent': '@ SAC', 'points': 26.5, 'rebounds': 6.8, 'assists': 5.0, 'steals': 0.9, 'blocks': 1.6, 'fg_pct': 49.8, 'three_pct': 37.8},
            {'opponent': 'vs MEM', 'points': 31.3, 'rebounds': 8.2, 'assists': 6.8, 'steals': 1.3, 'blocks': 2.1, 'fg_pct': 54.7, 'three_pct': 43.2},
            {'opponent': '@ MIN', 'points': 25.2, 'rebounds': 6.3, 'assists': 4.9, 'steals': 0.7, 'blocks': 1.4, 'fg_pct': 48.1, 'three_pct': 36.4},
            {'opponent': 'vs LAC', 'points': 29.7, 'rebounds': 7.5, 'assists': 5.5, 'steals': 1.1, 'blocks': 1.7, 'fg_pct': 52.3, 'three_pct': 40.1},
            {'opponent': '@ DAL', 'points': 27.1, 'rebounds': 6.9, 'assists': 5.2, 'steals': 0.8, 'blocks': 1.5, 'fg_pct': 50.5, 'three_pct': 38.7},
            {'opponent': 'vs OKC', 'points': 32.4, 'rebounds': 8.0, 'assists': 6.5, 'steals': 1.4, 'blocks': 2.0, 'fg_pct': 55.1, 'three_pct': 44.5},
            {'opponent': '@ NOP', 'points': 26.8, 'rebounds': 6.7, 'assists': 5.1, 'steals': 0.9, 'blocks': 1.3, 'fg_pct': 49.2, 'three_pct': 37.2},
        ],
        'season_average': {
            'points': 28.2,
            'rebounds': 7.1,
            'assists': 5.6,
            'steals': 1.0,
            'blocks': 1.6,
            'fg_pct': 51.2,
            'three_pct': 39.4
        }
    },
    {
        'id': 'giannis-antetokounmpo',
        'name': 'Giannis Antetokounmpo',
        'jersey': 34,
        'team': 'Milwaukee Bucks',
        'position': 'Forward',
        'initials': 'GA',
        'last_10_games': [
            {'opponent': 'vs BOS', 'points': 29.5, 'rebounds': 11.0, 'assists': 5.5, 'steals': 1.2, 'blocks': 1.8, 'fg_pct': 58.3, 'three_pct': 28.5},
            {'opponent': '@ MIA', 'points': 35.2, 'rebounds': 12.3, 'assists': 6.1, 'steals': 1.5, 'blocks': 2.2, 'fg_pct': 62.1, 'three_pct': 33.3},
            {'opponent': 'vs PHI', 'points': 28.8, 'rebounds': 10.8, 'assists': 4.9, 'steals': 1.0, 'blocks': 1.6, 'fg_pct': 56.7, 'three_pct': 25.0},
            {'opponent': '@ CLE', 'points': 32.1, 'rebounds': 11.5, 'assists': 5.2, 'steals': 1.3, 'blocks': 1.9, 'fg_pct': 59.8, 'three_pct': 30.0},
            {'opponent': 'vs TOR', 'points': 30.7, 'rebounds': 12.1, 'assists': 5.8, 'steals': 1.4, 'blocks': 2.0, 'fg_pct': 60.5, 'three_pct': 31.2},
            {'opponent': '@ DET', 'points': 27.3, 'rebounds': 10.2, 'assists': 4.6, 'steals': 0.9, 'blocks': 1.5, 'fg_pct': 55.4, 'three_pct': 27.5},
            {'opponent': 'vs CHI', 'points': 33.8, 'rebounds': 13.2, 'assists': 6.5, 'steals': 1.6, 'blocks': 2.3, 'fg_pct': 63.2, 'three_pct': 35.0},
            {'opponent': '@ ATL', 'points': 29.9, 'rebounds': 11.3, 'assists': 5.1, 'steals': 1.1, 'blocks': 1.7, 'fg_pct': 58.9, 'three_pct': 29.8},
            {'opponent': 'vs WAS', 'points': 31.5, 'rebounds': 12.5, 'assists': 5.9, 'steals': 1.5, 'blocks': 2.1, 'fg_pct': 61.3, 'three_pct': 32.5},
            {'opponent': '@ IND', 'points': 28.2, 'rebounds': 10.5, 'assists': 4.8, 'steals': 1.0, 'blocks': 1.6, 'fg_pct': 57.1, 'three_pct': 28.0},
        ],
        'season_average': {
            'points': 30.7,
            'rebounds': 11.5,
            'assists': 5.4,
            'steals': 1.3,
            'blocks': 1.9,
            'fg_pct': 59.3,
            'three_pct': 30.1
        }
    },
    {
        'id': 'luka-doncic',
        'name': 'Luka Dončić',
        'jersey': 77,
        'team': 'Dallas Mavericks',
        'position': 'Guard',
        'initials': 'LD',
        'last_10_games': [
            {'opponent': 'vs GSW', 'points': 27.9, 'rebounds': 9.0, 'assists': 9.2, 'steals': 1.3, 'blocks': 0.5, 'fg_pct': 46.8, 'three_pct': 36.5},
            {'opponent': '@ LAL', 'points': 31.2, 'rebounds': 8.5, 'assists': 10.1, 'steals': 1.5, 'blocks': 0.6, 'fg_pct': 49.3, 'three_pct': 39.2},
            {'opponent': 'vs PHX', 'points': 29.8, 'rebounds': 9.2, 'assists': 8.8, 'steals': 1.2, 'blocks': 0.4, 'fg_pct': 47.5, 'three_pct': 37.8},
            {'opponent': '@ SAC', 'points': 33.5, 'rebounds': 8.9, 'assists': 9.5, 'steals': 1.6, 'blocks': 0.7, 'fg_pct': 51.2, 'three_pct': 41.0},
            {'opponent': 'vs DEN', 'points': 30.5, 'rebounds': 9.5, 'assists': 10.8, 'steals': 1.4, 'blocks': 0.5, 'fg_pct': 48.9, 'three_pct': 38.5},
            {'opponent': '@ MEM', 'points': 28.3, 'rebounds': 8.7, 'assists': 9.0, 'steals': 1.1, 'blocks': 0.4, 'fg_pct': 46.2, 'three_pct': 35.8},
            {'opponent': 'vs MIN', 'points': 32.8, 'rebounds': 9.8, 'assists': 11.2, 'steals': 1.7, 'blocks': 0.8, 'fg_pct': 50.8, 'three_pct': 40.5},
            {'opponent': '@ OKC', 'points': 29.1, 'rebounds': 8.8, 'assists': 9.7, 'steals': 1.3, 'blocks': 0.5, 'fg_pct': 47.8, 'three_pct': 37.2},
            {'opponent': 'vs LAC', 'points': 31.9, 'rebounds': 9.3, 'assists': 10.5, 'steals': 1.5, 'blocks': 0.6, 'fg_pct': 49.7, 'three_pct': 39.8},
            {'opponent': '@ NOP', 'points': 28.7, 'rebounds': 8.5, 'assists': 9.3, 'steals': 1.2, 'blocks': 0.4, 'fg_pct': 46.5, 'three_pct': 36.2},
        ],
        'season_average': {
            'points': 30.4,
            'rebounds': 9.0,
            'assists': 9.8,
            'steals': 1.4,
            'blocks': 0.5,
            'fg_pct': 48.5,
            'three_pct': 38.3
        }
    }
]


@players_bp.route('', methods=['GET'])
def get_all_players():
    """
    Get all players (5 hardcoded for v1.0)
    Returns basic info for landing page cards
    """
    # Return simplified data for cards
    players_summary = [
        {
            'id': p['id'],
            'name': p['name'],
            'jersey': p['jersey'],
            'initials': p['initials'],
            'last_10_preview': p['last_10_games'][:4]  # First 4 games for card back
        }
        for p in HARDCODED_PLAYERS
    ]
    
    return jsonify({
        'players': players_summary,
        'count': len(players_summary)
    })


@players_bp.route('/<player_id>', methods=['GET'])
def get_player_detail(player_id):
    """
    Get detailed player information
    This is the function you'll refactor as a learning exercise!
    
    TODO: Refactor this function to:
    - Break into smaller helper functions
    - Add error handling
    - Add type hints
    - Implement caching
    """
    # Find player
    player = None
    for p in HARDCODED_PLAYERS:
        if p['id'] == player_id:
            player = p
            break
    
    if not player:
        return jsonify({'error': 'Player not found'}), 404
    
    return jsonify(player)


# TODO v1.5: Uncomment this when ready to fetch top performers dynamically
"""
@players_bp.route('/top-performers', methods=['GET'])
def get_top_performers():
    '''
    Fetch top 5 performers from NBA API based on fantasy points
    This will replace hardcoded players in v1.5
    '''
    from services.nba_api import fetch_top_performers
    from services.stats_calculator import calculate_fantasy_points
    
    # Get all players from NBA API
    all_players = fetch_top_performers(limit=50)
    
    # Calculate fantasy points for each
    for player in all_players:
        player['fantasy_points'] = calculate_fantasy_points(player['season_average'])
    
    # Sort by fantasy points
    all_players.sort(key=lambda x: x['fantasy_points'], reverse=True)
    
    # Return top 5
    return jsonify({
        'players': all_players[:5],
        'count': 5
    })
"""
