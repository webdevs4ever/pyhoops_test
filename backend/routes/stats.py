"""
Stats Routes
Handles statistics calculations and predictions

STATIC MODE ACTIVE: These routes are not called by the frontend right now.
The fantasy-points calculation currently lives in backend/services/stats_calculator.py (Python).

Before re-enabling Flask, review:
  1. get_fantasy_prediction() — this is the endpoint to wire up to PlayerDetail.jsx when ready.
     The UI doesn't show predicted fantasy points yet; that's a v1.5 feature to build.
  2. compare_recent_to_season() — also not wired to the UI yet. Good learning exercise.
  3. Both endpoints import HARDCODED_PLAYERS from routes/players.py — this circular-style import
     works but should be cleaned up before v1.5 (move data to a models/ layer instead).
"""

from flask import Blueprint, jsonify, request
from services.stats_calculator import calculate_fantasy_points, calculate_average_stats

stats_bp = Blueprint('stats', __name__)


@stats_bp.route('/<player_id>/fantasy-points', methods=['GET'])
def get_fantasy_prediction(player_id):
    """
    Calculate predicted fantasy points for next game
    Currently uses simple average of last 10 games
    
    TODO v2.0: Replace with PyTorch prediction model
    """
    from routes.players import HARDCODED_PLAYERS
    
    # Find player
    player = None
    for p in HARDCODED_PLAYERS:
        if p['id'] == player_id:
            player = p
            break
    
    if not player:
        return jsonify({'error': 'Player not found'}), 404
    
    # Calculate average stats from last 10 games
    avg_stats = calculate_average_stats(player['last_10_games'])
    
    # Calculate fantasy points from average
    predicted_points = calculate_fantasy_points(avg_stats)
    
    return jsonify({
        'player_id': player_id,
        'player_name': player['name'],
        'prediction': {
            'fantasy_points': round(predicted_points, 1),
            'method': 'simple_average',
            'confidence': 'medium',  # Placeholder for v2.0 ML confidence
            'based_on_games': 10
        },
        'average_stats': avg_stats
    })


@stats_bp.route('/<player_id>/compare-to-season', methods=['GET'])
def compare_recent_to_season(player_id):
    """
    Compare last 10 games average to season average
    Useful for trend analysis
    """
    from routes.players import HARDCODED_PLAYERS
    
    # Find player
    player = None
    for p in HARDCODED_PLAYERS:
        if p['id'] == player_id:
            player = p
            break
    
    if not player:
        return jsonify({'error': 'Player not found'}), 404
    
    # Calculate last 10 average
    recent_avg = calculate_average_stats(player['last_10_games'])
    season_avg = player['season_average']
    
    # Calculate differences
    comparison = {}
    for stat in ['points', 'rebounds', 'assists', 'steals', 'blocks']:
        recent = recent_avg.get(stat, 0)
        season = season_avg.get(stat, 0)
        diff = recent - season
        comparison[stat] = {
            'recent': round(recent, 1),
            'season': round(season, 1),
            'difference': round(diff, 1),
            'trending': 'up' if diff > 0 else 'down' if diff < 0 else 'stable'
        }
    
    return jsonify({
        'player_id': player_id,
        'player_name': player['name'],
        'comparison': comparison
    })
