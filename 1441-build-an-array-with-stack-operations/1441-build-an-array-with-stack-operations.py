class Solution:
    def buildArray(self, target: list[int], n: int) -> list[str]:
        ans=[]
        tar= len(target)
        i=0
        counter=1
        while(i<tar):
            while counter<target[i]:
                ans.append("Push")
                ans.append("Pop")
                counter+=1
            if counter==target[i]:
                ans.append("Push")
                counter+=1
            i+=1
        return ans