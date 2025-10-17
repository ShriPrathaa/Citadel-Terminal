import random
from operator import itemgetter


"""
Adaptive defence
Assesses the enemy's defence and decides which side of the wall should
have an opening so that our EMPs attack weaker side.
"""


def build_defences_with_adaptive_opening(
    game_state, units, is_right_opening, is_wall_open
):

    # Place destructors that attack enemy units
    #destructor_locations = [[2, 13], [3, 13], [10, 13], [17, 13], [24, 13], [25, 13]]
    #game_state.attempt_spawn(units.DESTRUCTOR, destructor_locations)
    

    # Place destructors that attack enemy units
    destructor_locations =  [[0, 13], [2, 13], [3, 13], [4, 13], [23, 13], [24, 13], [25, 13], [27, 13], [5, 12], [22, 12], [6, 11], [21, 11], [7, 10], [8, 10], [9, 10], [10, 10], [17, 10], [18, 10], [19, 10], [20, 10], [10, 9], [11, 9], [12, 9], [13, 9], [14, 9], [15, 9], [16, 9], [17, 9], [7, 11], [20, 11], [8, 11], [19, 11]]
    game_state.attempt_spawn(units.DESTRUCTOR, destructor_locations)
    for location in destructor_locations:
        for unit in game_state.game_map[location]:
            if unit.health < 45:
                game_state.attempt_remove(location)
    save_cores = False

    # Save up cores until all wall-destructors are built
    if not all(map(game_state.contains_stationary_unit, destructor_locations)):
        save_cores = True
    if game_state.turn_number < 4:
        return [], True

    # Find the weaker side of enemy's defence
    # Open up our filter defence towards that side

    # final_filter_locs = list(filter_locs)

    

    #if is_right_opening and is_wall_open:
      #  remove_filter_at = [[23,12],[23,13]]
      #  new_destroyer_loc = [[4, 12],[4, 13]]
       # game_state.attempt_remove(remove_filter_at)

    #elif is_wall_open:
     #   remove_filter_at = [[4, 12],[4, 13]]
     #   new_destroyer_loc = [[23,12],[23,13]]
     #   game_state.attempt_remove(remove_filter_at)

    #else:
      #  new_destroyer_loc = [[4, 12],[4, 13],[23,12],[23,13]]

    
    return  save_cores


