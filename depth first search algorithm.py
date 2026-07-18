def dfs(adj_matrix, node_label):
    n = len(adj_matrix)
    result = []
    if isinstance(node_label,int):
        if node_label >= 0 and node_label <= n-1:
            stack=[node_label]
            while stack != []:
                node_label= stack.pop()
                if node_label not in result:
                    for i in range(n):
                        if adj_matrix[node_label][i] == 1:
                            stack.append(i)
                    result.append(node_label)
            return result
                
        #visited = [] we start of adj_matrix[node_label] we loop through the values and find where it
        #connects and add it to visited then use the index number that is inside the matrix [node_label] [this one]
        #and use it to be the new node_label and put it as visited then do same thing until the whole list is visited then
        #we go back without recording it in visited since we already did but we check if there is connection between another
        #branch of the tree in the example below the matrix [0] but idk how to do this part yet [1,2,0] visited = [1] pop()
        #list = [2,3,0] visited = [2] pop()
        



print(dfs([[0, 1, 0, 0], [1, 0, 1, 0], [0, 1, 0, 1], [0, 0, 1, 0]], 1))
