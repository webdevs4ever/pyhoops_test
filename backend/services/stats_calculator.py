"""
Stats Calculator Service
Contains functions for calculating statistics and fantasy points

These functions are used in the Quiz Mode challenges!
Students will practice refactoring and improving these.
"""


def calculate_fantasy_points(stats):
    """
    Calculate fantasy points using standard scoring
    
    QUIZ CHALLENGE: Students fill in the multipliers
    
    Standard Fantasy Scoring:
    - Points: 1.0x
    - Rebounds: 1.2x
    - Assists: 1.5x
    - Steals: 3.0x
    - Blocks: 3.0x
    - Turnovers: -1.0x
    
    Args:
        stats (dict): Dictionary with player stats
        
    Returns:
        float: Total fantasy points
    """
    points = stats.get('points', 0)
    rebounds = stats.get('rebounds', 0)
    assists = stats.get('assists', 0)
    steals = stats.get('steals', 0)
    blocks = stats.get('blocks', 0)
    turnovers = stats.get('turnovers', 0)
    
    # Fantasy calculation
    fantasy_score = (
        points * 1.0 +
        rebounds * 1.2 +
        assists * 1.5 +
        steals * 3.0 +
        blocks * 3.0 +
        turnovers * -1.0
    )
    
    return fantasy_score


def calculate_average_stats(games_list):
    """
    Calculate average stats from a list of games
    
    QUIZ CHALLENGE: Students complete this function
    
    Args:
        games_list (list): List of game stat dictionaries
        
    Returns:
        dict: Average stats across all games
    """
    if not games_list:
        return {}
    
    # Initialize totals
    total = {
        'points': 0,
        'rebounds': 0,
        'assists': 0,
        'steals': 0,
        'blocks': 0,
        'fg_pct': 0,
        'three_pct': 0
    }
    
    # Sum up all stats
    for game in games_list:
        for stat in total.keys():
            total[stat] += game.get(stat, 0)
    
    # Calculate averages
    num_games = len(games_list)
    averages = {}
    for stat, value in total.items():
        averages[stat] = value / num_games
    
    return averages


def predict_next_game_simple(last_n_games, n=10):
    """
    Simple prediction: average of last N games
    This is v1.0 - will be replaced with PyTorch in v2.0
    
    Args:
        last_n_games (list): Recent game stats
        n (int): Number of games to average (default 10)
        
    Returns:
        dict: Predicted stats for next game
    """
    # Get last N games
    recent_games = last_n_games[:n]
    
    # Calculate average
    prediction = calculate_average_stats(recent_games)
    
    # Add prediction metadata
    prediction['prediction_method'] = 'simple_average'
    prediction['games_analyzed'] = len(recent_games)
    
    return prediction


# TODO v2.0: PyTorch prediction model
"""
def predict_next_game_ml(player_id, historical_data):
    '''
    ML-based prediction using PyTorch
    
    Will consider:
    - Recent trends (hot/cold streaks)
    - Opponent defensive rating
    - Home/away splits
    - Rest days
    - Historical performance vs opponent
    '''
    import torch
    from models.predictor_nn import FantasyPointsPredictor
    
    # Load trained model
    model = FantasyPointsPredictor.load('models/trained/fantasy_predictor.pth')
    
    # Prepare input features
    features = prepare_features(player_id, historical_data)
    
    # Make prediction
    with torch.no_grad():
        prediction = model(features)
    
    return prediction
"""
