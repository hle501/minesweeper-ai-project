# ==============================CS-199==================================
# FILE:			MyAI.py
#
# AUTHOR: 		Justin Chung
#
# DESCRIPTION:	This file contains the MyAI class. You will implement your
#				agent in this file. You will write the 'getAction' function,
#				the constructor, and any additional helper functions.
#
# NOTES: 		- MyAI inherits from the abstract AI class in AI.py.
#
#				- DO NOT MAKE CHANGES TO THIS FILE.
# ==============================CS-199==================================

from AI import AI
from Action import Action
import time
import random

maxTime = 300.0

class MyAI( AI ):

	class Tile(): # Used to fill self._board
		def __init__(self, isCovered, mineFlag, tileNumber):
			self._isCovered = isCovered # 0 for uncovered, 1 for covered
			self._mineFlag = mineFlag # 0 for no mine, 1 for mine
			self._tileNumber = tileNumber # 0 to 8, -1 for unknown


	def __init__(self, rowDimension, colDimension, totalMines, startX, startY):
		########################################################################
		#							YOUR CODE BEGINS						   #
		########################################################################
		self._rowDim = rowDimension
		self._colDim = colDimension
		# board matrix initialized with Tile (initialized tileNumber to -1 for unknown mines)
		self._board = [[self.Tile(1, 0, -1) for _ in range(colDimension)] for _ in range(rowDimension)]
		self._totalMines = totalMines
		self._previousTile = (startX, startY)
		# queue storing safe coordinates that are 100% safe
		self._safeMove = []
		self._totalTimeElapsed = 0.0
		self._previousTime = time.time()
		########################################################################
		#							YOUR CODE ENDS							   #
		########################################################################

		
	def getAction(self, number: int) -> "Action Object":
		#print(f"Safe Queue Size: {len(self._safeMove)}")
		########################################################################
		#							YOUR CODE BEGINS						   #
		########################################################################
		self._totalTimeElapsed += time.time() - self._previousTime
		remainingTime = maxTime - self._totalTimeElapsed

		if (remainingTime < 3.0):
			# make random move
			coveredTiles, potentialTiles = self._getCoveredTiles()
			if len(potentialTiles) > 0:
				randomTile = random.choice(potentialTiles)
				next_x, next_y = randomTile
				self._previousTile = (next_x, next_y)
				return Action(AI.Action.UNCOVER, next_x, next_y)

			return Action(AI.Action.LEAVE)

		else:
			timeStart = time.time()

			# get a coordinate just uncovered
			last_x, last_y = self._previousTile
			
			# update the board with the hint number
			self._updateBoard(last_x, last_y, number)
			
			self._scanAndUpdateBoard()
			coveredTiles, potentialTiles = self._getCoveredTiles()

			# Record Time
			timeEnd = time.time()
			self._totalTimeElapsed += timeEnd - timeStart
			self._previousTime = timeEnd

			# LEAVE, if number of coveredTiles equals number of flagged tiles
			if len(coveredTiles) == self._totalMines: 
				return Action(AI.Action.LEAVE)

			# Check if having any safe coordinates
			if len(self._safeMove) > 0:
				# pop and store the first safe coord
				next_x, next_y = self._safeMove.pop(0)
				# update the previousTile with the poped coords
				self._previousTile = (next_x, next_y)

				# iterate the function until uncover all safe coords
				return Action(AI.Action.UNCOVER, next_x, next_y)

			# Make a guess on ran
			elif len(potentialTiles) > 0:
				randomTile = random.choice(potentialTiles)
				next_x, next_y = randomTile
				self._previousTile = (next_x, next_y)
				return Action(AI.Action.UNCOVER, next_x, next_y)

			return Action(AI.Action.LEAVE)
		########################################################################
		#							YOUR CODE ENDS							   #
		########################################################################

	
	def _getCoveredTiles(self):
		coveredTiles = []
		potentialTiles = [] # tiles for random guess
		for dy in range(self._rowDim):
			for dx in range(self._colDim):
				if self._board[dy][dx]._isCovered == 1:
					coveredTiles.append((dx, dy))
					if (dx, dy) not in self._safeMove and self._board[dy][dx]._mineFlag == 0:
						potentialTiles.append((dx, dy))

		return coveredTiles, potentialTiles
	

	def _scanAndUpdateBoard(self) -> None:
		newInfoFound = True

		while newInfoFound :
			newInfoFound = False

			for dy in range(self._rowDim):
				for dx in range(self._colDim):
					currTile = self._board[dy][dx]

					if currTile._isCovered == 0 and currTile._tileNumber >= 0:

						unFlaggedCoveredNeighbors, flaggedNeighbors = self._getNeighbors(dx, dy)
						effectiveLabel = currTile._tileNumber - len(flaggedNeighbors)
						
						# uncover safe neighbors 
						if effectiveLabel == 0 and len(unFlaggedCoveredNeighbors) > 0:
							#print(f"Logic Found Safe Tiles at {unFlaggedCoveredNeighbors} from Hint {currTile._tileNumber} at ({dx}, {dy})")
							for (nx, ny) in unFlaggedCoveredNeighbors:
								if self._board[ny][nx]._mineFlag == 0 and self._board[ny][nx]._isCovered == 1:
									if (nx, ny) not in self._safeMove:
										self._safeMove.append((nx, ny))
										newInfoFound = True
						
						# flag all covered unflagged neighbors
						elif effectiveLabel == len(unFlaggedCoveredNeighbors) and len(unFlaggedCoveredNeighbors) > 0:
							
							for (nx, ny) in unFlaggedCoveredNeighbors:
								if self._board[ny][nx]._mineFlag == 0:
									self._board[ny][nx]._mineFlag = 1
									newInfoFound = True

			# collect tiles in frontier and compare them when basic logic yields no new info
			if not newInfoFound:
				frontier = []

				for dy in range(self._rowDim):
					for dx in range(self._colDim):
						currTile = self._board[dy][dx]

						if currTile._isCovered == 0 and currTile._tileNumber >= 0:
							unFlaggedCoveredNeighbors, flaggedNeighbors = self._getNeighbors(dx, dy)
							effectiveLabel = currTile._tileNumber - len(flaggedNeighbors)

							if len(unFlaggedCoveredNeighbors) > 0:
								# Store (coordinates, set of unflagged covered neighbors, effective label)
								frontier.append(((dx, dy), set(unFlaggedCoveredNeighbors), effectiveLabel))

				# Compare all combinations 1-on-1
				for i in range(len(frontier)):
					for j in range(len(frontier)):
						if i == j: continue
						
						posA, setA, labelA = frontier[i]
						posB, setB, labelB = frontier[j]

						# If neighbors of tile A are a proper subset of neighbors of tile B (A ⊂ B)
						if setA.issubset(setB) and setA != setB:
							diffSet = setB - setA
							diffLabel = labelB - labelA

							# If the difference in effective labels is 0, the remaining tiles in B are safe
							if diffLabel == 0:
								for (nx, ny) in diffSet:
									if self._board[ny][nx]._mineFlag == 0 and self._board[ny][nx]._isCovered == 1:
										if (nx, ny) not in self._safeMove:
											self._safeMove.append((nx, ny))
											newInfoFound = True

							# If the difference equals the number of remaining tiles in B, they are all mines
							elif diffLabel == len(diffSet):
								for (nx, ny) in diffSet:
									if self._board[ny][nx]._mineFlag == 0:
										self._board[ny][nx]._mineFlag = 1
										newInfoFound = True
										
					if newInfoFound: break

					
						
	def _getNeighbors(self, lx: int, ly: int):
		unFlaggedCoveredNeighbors = []
		flaggedNeighbors = []

		for dx in [-1, 0, 1]:
			for dy in [-1, 0, 1]:

				# skip the tile itself
				if dx == 0 and dy == 0:
					continue
				
				# calculate and get neighbor x and y
				nx = lx + dx
				ny = ly + dy

				# boundary check
				if 0 <= nx < self._colDim and 0 <= ny < self._rowDim:
					# check if neighbor is covered
					if self._board[ny][nx]._isCovered == 1:
						if self._board[ny][nx]._mineFlag == 1:
							flaggedNeighbors.append((nx, ny))
						else :
							unFlaggedCoveredNeighbors.append((nx, ny))

		return unFlaggedCoveredNeighbors, flaggedNeighbors

	
	def _updateBoard(self, lx: int, ly: int, number: int) -> None:
		self._board[ly][lx]._isCovered = 0
		self._board[ly][lx]._tileNumber = number
