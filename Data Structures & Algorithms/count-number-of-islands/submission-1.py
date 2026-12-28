class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        
        # First I need to loop over the grid 
        # we are changing the input grid

        counter = 0

        # this one here will take a 1 and will call itself until we find the end of the island 
        # to call itself on the neighbours 

        def found_island(i, j):

            # found_island is called on a 1 first, what it does basically is to turn to 0 all the elements part of the island that is connected to i, j

            grid[i][j] = 0

            # grid[i][j] == 1 so we need to explore the 4 cases 
            # Check the left - consider the edge case still 

            if j-1 >= 0 and grid[i][j-1] == 1:
                found_island(i, j-1) # come back to it in a second to understand what to return here

            if j+1 <= len(grid[i])-1 and grid[i][j+1] == 1:
                found_island(i, j+1) # come back to it in a second to understand what to return here

            if i+1 < len(grid) and grid[i+1][j] == 1:
                found_island(i+1, j)

            if i-1 >= 0 and grid[i-1][j] == 1:
                found_island(i-1, j)

            
        for i, r in enumerate(grid): # looping over the rows
            for j, c in enumerate(r): # looping over the columns

                grid[i][j] = int(grid[i][j])

        for i, r in enumerate(grid): # looping over the rows
            for j, c in enumerate(r): # looping over the columns

                # check if the element is a one 
                if grid[i][j] == 1:
                    found_island(i, j)
                    counter += 1

        return counter