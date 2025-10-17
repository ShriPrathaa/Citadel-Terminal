def build_defences(game_state, units, is_right_opening):

    # Encryptors
    encryptor_locations_1 = [[13, 7], [14, 7]]
    game_state.attempt_spawn(units.ENCRYPTOR, encryptor_locations_1)
    
    dest_loc_1 = [[4, 13], [5, 13], [6, 13], [7, 13], [20, 13], [21, 13], [22, 13], [23, 13], [7, 12], [8, 12], [19, 12], [20, 12], [8, 11], [9, 11], [10, 11], [11, 11], [16, 11], [17, 11], [18, 11], [19, 11], [11, 10], [12, 10], [13, 10], [14, 10], [15, 10], [16, 10]]
    game_state.attempt_spawn(units.DESTRUCTOR, dest_loc_1)
    

    # Upgrade encryptors
    game_state.attempt_upgrade(encryptor_locations_1)
    
    dest_loc = [[2, 11], [25, 11], [5, 8], [22, 8], [6, 7], [21, 7], [7, 6], [20, 6], [8, 5], [19, 5], [9, 4], [18, 4], [10, 3], [17, 3], [11, 2], [16, 2], [12, 1], [15, 1], [13, 0], [14, 0]]
    game_state.attempt_spawn(units.DESTRUCTOR, dest_loc)
    for location in dest_loc:
        for unit in game_state.game_map[location]:
            if unit.health < 50:
                game_state.attempt_remove(location)
                
    dest_loc = [[3, 11], [24, 11], [6, 8], [21, 8], [7, 7], [20, 7], [8, 6], [19, 6], [9, 5], [18, 5], [10, 4], [17, 4], [11, 3], [16, 3], [12, 2], [15, 2], [13, 1], [14, 1]]
    game_state.attempt_spawn(units.DESTRUCTOR, dest_loc)
    for location in dest_loc:
        for unit in game_state.game_map[location]:
            if unit.health < 50:
                game_state.attempt_remove(location)
                
    for location in dest_loc_1:
        for unit in game_state.game_map[location]:
            if unit.health < 45:
                game_state.attempt_remove(location)
                
    dest_loc = [[12, 10], [13, 10], [14, 10], [15, 10], [10, 7], [17, 7], [11, 6], [16, 6], [12, 5], [15, 5], [13, 4], [14, 4]]
    game_state.attempt_spawn(units.DESTRUCTOR, dest_loc)
    for location in dest_loc:
        for unit in game_state.game_map[location]:
            if unit.health < 50:
                game_state.attempt_remove(location)
                
     # Encryptors
    encryptor_locations_2 = [[13, 8], [14, 8]]
    game_state.attempt_spawn(units.ENCRYPTOR, encryptor_locations_2)

    # Upgrade encryptors
    game_state.attempt_upgrade(encryptor_locations_2)

    # Upgrade destructors in the back
    dest_loc = [[24,11],[3,11]]
    game_state.attempt_spawn(units.DESTRUCTOR, dest_loc)
    
    # Two more encryptors
    encryptor_locations = [[11, 8], [16, 8]]
    game_state.attempt_spawn(units.ENCRYPTOR, encryptor_locations)
    game_state.attempt_upgrade(encryptor_locations)
    
    # Two more encryptors
    encryptor_locations = [[10, 8], [17, 8]]
    game_state.attempt_spawn(units.ENCRYPTOR, encryptor_locations)
    game_state.attempt_upgrade(encryptor_locations)
        
    encryptor_locations = [[12, 8], [15, 8]]
    game_state.attempt_spawn(units.ENCRYPTOR, encryptor_locations)

    # Two more encryptors
    
    game_state.attempt_upgrade(encryptor_locations)

    # Center Destructors
    destructor_locations = [[7, 13], [8, 13], [9, 13], [10, 13], [11, 13], [12, 13], [13, 13], [14, 13], [15, 13], [16, 13], [17, 13], [18, 13], [19, 13], [20, 13], [10, 12], [11, 12], [12, 12], [13, 12], [14, 12], [15, 12], [16, 12], [17, 12], [18, 12]]
    
    game_state.attempt_spawn(units.DESTRUCTOR, destructor_locations)
    
    
    
    # Two more encryptors
    encryptor_locations = [[8, 9], [9, 9], [18, 9], [19, 9], [9, 8], [18, 8]]
    game_state.attempt_spawn(units.ENCRYPTOR, encryptor_locations)
    game_state.attempt_upgrade(encryptor_locations)
    
    #destructors_upgrade
    dest_loc = [[0, 13], [2, 13], [3, 13], [24, 13], [25, 13], [27, 13], [5, 12], [22, 12], [6, 11], [7, 11], [20, 11], [21, 11], [7, 10], [8, 10], [9, 10], [10, 10], [17, 10], [18, 10], [19, 10], [20, 10], [10, 9], [11, 9], [12, 9], [13, 9], [14, 9], [15, 9], [16, 9], [17, 9]]
    game_state.attempt_spawn(units.DESTRUCTOR, dest_loc)
    game_state.attempt_upgrade(dest_loc)
    
    

    
