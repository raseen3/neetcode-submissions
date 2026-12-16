class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        # Sort by position (descending)
        # iterate position with speed, position can be greater than positon to left
        # after reaching target record time in set
        # return len of time set
        new_list = []
        for i in range(len(position)):
            new_list.append((position[i], speed[i]))
        new_list = sorted(new_list, key=lambda e: e[0], reverse=True)
        sorted_position = []
        sorted_speed = []
        for i in range(len(new_list)):
            sorted_position.append(new_list[i][0])
            sorted_speed.append(new_list[i][1])
        time = [(target - sorted_position[i])/sorted_speed[i] for i in range(len(sorted_position))]
        stack = []
        stack.append(time[0])
        # print(f"Sorted Position: {sorted_position}")
        # print(f"Sorted Speed: {sorted_speed}")
        # print(f"Time: {time}")
        for i in range(len(time)):
            if time[i] > stack[-1]:
                stack.append(time[i])
                # print(f"stack: {stack} i: {i}")
        return len(stack)