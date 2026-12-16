class Solution:
    def simplifyPath(self, path: str) -> str:
        splitPath = path.split("/")
        output=[]
        for i in splitPath:
            if i:
                if i == ".":
                    continue
                elif i == "..":
                    if output:
                        output.pop()
                else:
                    output.append(i)
                    print(i) 
            print(output)
        output = "/".join(output)
        if output == "/":
            print(" hello")
        else :
            return "/" + output