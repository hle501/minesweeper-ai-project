# Minesweeper-AI-Project

Minesweeper AI Project

Our Final AI continuously scans the board to calculate each tile's effective label, which is equal to tile number - flagged neighbors. If this label is 0, all unflagged covered neighbors are appended to the safe list. If the label equals the number of unflagged covered neighbors, those neighbors are flagged as mines. The board loops until no new information is found.

To handle complex situations when this basic logic stalls, we implemented a subset pattern recognition algorithm. The AI collects "frontier" tiles and compares them 1-on-1. If the unflagged neighbors of Tile A form a proper subset of Tile B's neighbors, we calculate the difference in their effective labels. If the difference is 0, Tile B's exclusive neighbors are safe; if the difference equals the number of those exclusive neighbors, they are guaranteed mines. This efficiently handles classic 1-1 and 1-2 patterns and drastically improves our Expert difficulty completion rate. 

The AI pops its next move from the safe list. If the list is empty, it guesses a random unflagged covered tile. The AI leaves the game when the remaining covered tiles equal the total number of mines.

### Final AI algorithm's performance:

| Board Size | Sample Size | Score | Worlds Complete |
| --- | --- | --- | --- |
| 5x5 | 1000 | 1000 | 1000 | 
| 8x8 | 1000 | 811 | 811 |
| 16x16 | 1000 | 1494 | 747 |
| 16x30 | 1000 | 516 | 172 |
| **Total Summary** | **4000** | **3821** | **2730** |

To further improve the performance of our system, especially on the Expert difficulty, we could replace our current fallback random guessing mechanism with a probability-based heuristic model. Currently, when the AI exhausts both basic and subset logic and no 100% safe moves are deducible, it selects a completely random unflagged tile. Instead, the system could be enhanced to calculate the probability of each covered tile containing a mine, based on the remaining global mine count and the overlapping constraints of the frontier tiles. By prioritizing tiles with the lowest mathematical probability of containing a mine, or strategically choosing edge and corner tiles, the AI's survival rate during forced guesses would significantly increase. 

Additionally, implementing a contradiction-based backtracking search could further optimize the system. By having the AI temporarily assume a specific tile is a mine and checking if that assumption causes logical contradictions with neighboring hint numbers, the AI could deduce 100% safe tiles in deeply entangled situations that involve more than two overlapping sets. 
