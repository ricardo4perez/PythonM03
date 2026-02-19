def ft_achievement_tracker():
    alice_ach = set(['first_kill', 'level_10', 'treasure_hunter',
                     'speed_demon'])
    bob_ach = set(['first_kill', 'level_10', 'boss_slayer', 'collector'])
    charl_ach = set(['level_10', 'treasure_hunter', 'boss_slayer',
                     'speed_demon', 'perfectionist'])

    print("=== Achievement Tracker System ===\n")

    # Display each player's achievements
    print(f"Player alice achievements: {alice_ach}")
    print(f"Player bob achievements: {bob_ach}")
    print(f"Player charlie achievements: {charl_ach}")
    print("\n=== Achievement Analytics ===")
    # Calculate all unique achievements (union of all sets)
    all_achievements = alice_ach.union(bob_ach).union(charl_ach)
    print(f"All unique achievements: {all_achievements}")
    # Total unique achievements
    print(f"Total unique achievements: {len(all_achievements)}\n")
    # Common achievements to all players (intersection of all sets)
    common_all = alice_ach.intersection(bob_ach).intersection(charl_ach)
    print(f"Common to all players: {common_all}")
    # Find rare achievements (only 1 player has it)
    rare_achievements = set()
    for achievement in all_achievements:
        count = 0
        if achievement in alice_ach:
            count += 1
        if achievement in bob_ach:
            count += 1
        if achievement in charl_ach:
            count += 1
        if count == 1:
            rare_achievements = rare_achievements.union(set([achievement]))
    print(f"Rare achievements (1 player): {rare_achievements}\n")
    # Compare Alice and Bob
    alice_bob_common = alice_ach.intersection(bob_ach)
    print(f"Alice vs Bob common: {alice_bob_common}")
    # Alice unique (achievements Alice has but Bob doesn't)
    alice_unique = alice_ach.difference(bob_ach)
    print(f"Alice unique: {alice_unique}")
    # Bob unique (achievements Bob has but Alice doesn't)
    bob_unique = bob_ach.difference(alice_ach)
    print(f"Bob unique: {bob_unique}")


if __name__ == "__main__":
    ft_achievement_tracker()
