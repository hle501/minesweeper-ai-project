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

maxTime = 600.0

class MyAI( AI ):

	class Tile(): # Used to fill self._board
		def __init__(self, isCovered, mineFlag, tileNumber):
			self._isCovered = isCovered # 0 for uncovered, 1 for covered
			self._mineFlag = mineFlag # 0 for no mine, 1 for mine
			self._tileNumber = tileNumber # 0 to 8

	def __init__(self, rowDimension, colDimension, totalMines, startX, startY):

		########################################################################
		#							YOUR CODE BEGINS						   #
		########################################################################
		self._rowDim = rowDimension
		self._colDim = colDimension
		# board matrix initialized with None
		self._board = [[None for _ in range(colDimension)] for _ in range(rowDimension)]
		self._totalMines = totalMines
		self._previousTile = (startX, startY)
		self._totalTimeElapsed = 0.0
		self._previousTime = time.time()
		########################################################################
		#							YOUR CODE ENDS							   #
		########################################################################

		
	def getAction(self, number: int) -> "Action Object":

		########################################################################
		#							YOUR CODE BEGINS						   #
		########################################################################
		self._totalTimeElapsed += time.time() - self._previousTime
		remainingTime = maxTime - self._totalTimeElapsed

		if (remainingTime < 3.0):
			# make random move
			# implement later
			pass
		else:
			timeStart = time.time()

			# implement logic later

			timeEnd = time.time()
			self._totalTimeElapsed += timeEnd - timeStart
			self._previousTime = timeEnd
		
			return Action(AI.Action.LEAVE)
		########################################################################
		#							YOUR CODE ENDS							   #
		########################################################################
