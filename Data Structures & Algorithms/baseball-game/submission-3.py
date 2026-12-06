class Solution:
    def calPoints(self, operations: List[str]) -> int:
        score = []
        for op in operations:

            if op == "C":
                score.pop()
            elif op == "+":
                score.append(score[-1] + score[-2])
            elif op == "D":
                score.append(score[-1] * 2)
            else:
                score.append(int(op))
            
        total = 0
        for val in score:
            total = total + val
        
        return total