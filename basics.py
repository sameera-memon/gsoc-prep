
def find_easy_tasks(task_list):
    for task in task_list:
        if "fix" in task:
            print("beginner task found:", task)
            
github_tasks=["fix typo", "crash on login", "fix broken link"]
website_tasks=["redesign homepage", "fix button alignment"]
print("github")
find_easy_tasks(github_tasks)
print("website")
find_easy_tasks(website_tasks)
