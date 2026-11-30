# Git and Version Control Notes

Run these commands from the project folder to create a local Git repository:

```bash
git init
git add .
git commit -m "Unit 2: add collection management and data structure demonstrations"
git branch -M main
```

To connect a remote repository, create an empty repository on your Git hosting
service and then run the remote URL command supplied by that service:

```bash
git remote add origin <your-repository-url>
git push -u origin main
```

A remote URL is intentionally not invented or included.
