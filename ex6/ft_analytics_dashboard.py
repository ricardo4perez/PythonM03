def ft_analytics_dashboard():
    players_data = [
        {'name': 'alice', 'score': 2300, 'level': 15, 'region': 'north',
         'active': True},
        {'name': 'bob', 'score': 1800, 'level': 12, 'region': 'east',
         'active': True},
        {'name': 'charlie', 'score': 2150, 'level': 18, 'region': 'central',
         'active': True},
        {'name': 'diana', 'score': 2050, 'level': 14, 'region': 'north',
         'active': False},
        {'name': 'eve', 'score': 1600, 'level': 10, 'region': 'east',
         'active': False},
        {'name': 'frank', 'score': 900, 'level': 8, 'region': 'south',
         'active': False},
    ]
    achievements_data = [
        {'player': 'alice', 'achievement': 'first_kill'},
        {'player': 'alice', 'achievement': 'level_10'},
        {'player': 'alice', 'achievement': 'boss_slayer'},
        {'player': 'alice', 'achievement': 'treasure_hunter'},
        {'player': 'alice', 'achievement': 'speed_demon'},
        {'player': 'bob', 'achievement': 'first_kill'},
        {'player': 'bob', 'achievement': 'level_10'},
        {'player': 'bob', 'achievement': 'collector'},
        {'player': 'charlie', 'achievement': 'first_kill'},
        {'player': 'charlie', 'achievement': 'level_10'},
        {'player': 'charlie', 'achievement': 'boss_slayer'},
        {'player': 'charlie', 'achievement': 'treasure_hunter'},
        {'player': 'charlie', 'achievement': 'speed_demon'},
        {'player': 'charlie', 'achievement': 'perfectionist'},
        {'player': 'charlie', 'achievement': 'legend'},
        {'player': 'diana', 'achievement': 'first_kill'},
        {'player': 'diana', 'achievement': 'level_10'},
    ]
    print("=== Game Analytics Dashboard ===")
    # List Comprehension Examples
    print("\n=== List Comprehension Examples ===")
    # Filter high scorers (>2000)
    high_scorers = [p['name'] for p in players_data if p['score'] > 2000]
    print(f"High scorers (>2000): {high_scorers}")
    # Transform: double all scores
    scores_doubled = [p['score'] * 2 for p in players_data
                      if p['score'] > 2000]
    print(f"Scores doubled: {scores_doubled}")
    # Filter active players
    active_players = [p['name'] for p in players_data if p['active']]
    print(f"Active players: {active_players}")
    # Dict Comprehension Examples
    print("\n=== Dict Comprehension Examples ===")
    # Create player scores mapping
    player_scores = {p['name']: p['score'] for p in players_data}
    # Show only top 3
    top_3_scores = {k: v for k, v in sorted(player_scores.items(),
                    key=lambda x: x[1], reverse=True)[:3]}
    print(f"Player scores: {top_3_scores}")
    # Categorize scores

    def get_category(score):
        if score >= 2000:
            return 'high'
        elif score >= 1500:
            return 'medium'
        else:
            return 'low'
    score_categories = {}
    for player in players_data:
        category = get_category(player['score'])
        score_categories[category] = score_categories.get(category, 0) + 1
    print(f"Score categories: {score_categories}")
    # Count achievements per player
    achievement_counts = {}
    for ach in achievements_data:
        player = ach['player']
        achievement_counts[player] = achievement_counts.get(player, 0) + 1
    # Show only top 3
    top_3_ach = {k: v for k, v in sorted(achievement_counts.items(),
                 key=lambda x: x[1], reverse=True)[:3]}
    print(f"Achievement counts: {top_3_ach}")
    # Set Comprehension Examples
    print("\n=== Set Comprehension Examples ===")
    # Unique players
    unique_players = {p['name'] for p in players_data}
    print(f"Unique players: {unique_players}")
    # Unique achievements
    unique_achievements = {a['achievement'] for a in achievements_data}
    # Show only first 3 for display
    sample_achievements = sorted(list(unique_achievements))[:3]
    print(f"Unique achievements: {set(sample_achievements)}")
    # Active regions (only from active players)
    active_regions = {p['region'] for p in players_data if p['active']}
    print(f"Active regions: {active_regions}")
    # Combined Analysis
    print("\n=== Combined Analysis ===")
    total_players = len(unique_players)
    print(f"Total players: {total_players}")
    total_unique_achievements = len(unique_achievements)
    print(f"Total unique achievements: {total_unique_achievements}")
    # Average score
    all_scores = [p['score'] for p in players_data]
    avg_score = sum(all_scores) / len(all_scores)
    print(f"Average score: {avg_score:.1f}")
    # Top performer
    top_player = max(players_data, key=lambda x: x['score'])
    top_player_name = top_player['name']
    top_player_score = top_player['score']
    top_player_achievements = achievement_counts.get(top_player_name, 0)
    print(f"Top performer: {top_player_name} ({top_player_score} points, "
          f"{top_player_achievements} achievements)")


if __name__ == "__main__":
    ft_analytics_dashboard()
