class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack=[]

        for t in tokens:
            if t=="+":
                stack.append(stack.pop()+stack.pop())
            
            elif t=="-":
                fst,sec=stack.pop(),stack.pop()
                stack.append(sec-fst)
            
            elif t=="*":
                stack.append(stack.pop()*stack.pop())
            
            elif t=="/":
                fst,sec=stack.pop(),stack.pop()
                stack.append(int(sec/fst))
            
            else:
                stack.append(int(t))
        
        return stack[0]