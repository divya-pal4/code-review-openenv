TASKS = [
    {
        "id": "easy",
        "code": "def add(a,b): return a+b",
        "tests": ["assert add(2,3)==5"]
    },
    {
        "id": "medium",
        "code": "def divide(a,b): return a/b",
        "tests": ["assert divide(4,2)==2"]
    },
    {
        "id": "hard",
        "code": """
def find_duplicates(arr):
    res=[]
    for i in range(len(arr)):
        for j in range(i+1,len(arr)):
            if arr[i]==arr[j]:
                res.append(arr[i])
    return res
""",
        "tests": ["assert find_duplicates([1,2,2])==[2]"]
    }
]
