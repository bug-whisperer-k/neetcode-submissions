class Solution:
    def calPoints(self, operations: List[str]) -> int:
        total = 0
        score = []
        for op in operations:
            if op == "C":
                total = total - score.pop()
            elif op == "+":
                total = total + score[-1] + score[-2]
                score.append(score[-1] + score[-2])
                
            elif op == "D":
                total = total + (score[-1] * 2)
                score.append(score[-1] * 2)
            else:
                total = total + int(op)
                score.append(int(op))

        
        return total