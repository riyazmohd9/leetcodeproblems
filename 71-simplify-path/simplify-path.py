class Solution:
    def simplifyPath(self, path: str) -> str:
        a = []
        for x in path.split('/'):
            if x == '..':
                if a:
                    a.pop()
            elif x and x != '.':
                a.append(x)
        return '/' + '/'.join(a)

        