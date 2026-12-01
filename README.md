# Automation and scripting with Python
In this lab, you will deepen your understanding of Python automation and scripting by integrating with an external API, automating data analysis and visualization tasks, and utilizing version control (Git) for efficient project management.
### Tips for completing this lab
As you navigate this lab, keep the following tips in mind:
- `### YOUR CODE HERE ###` indicates where you should write code. Be sure to replace this with your own code before running the code cell.
- Feel free to open the hints for additional guidance as you work on each task.
- You can save your work manually by clicking the save button (floppy disk icon) on the menu bar at the top of the notebook.
- You can also download your work locally by clicking File and then 'Download as' on the menu bar at the top of the notebook, and then specifying your preferred file format (e.g. Notebook (.ipynb)).

**Important Notice**

This notebook contains hidden validation cells that support automated grading.
Any cell where the comment starts with `# Checking` is part of the grading system.
Please do not modify, move, or delete these cells

## Scenario
You are a Python developer tasked with gathering sports betting and baseball statistics. You will load a CSV file to a DataFrame, perform some analysis, and generate visualizations, as you have done in previous material. After the data is processed, you will set up SendGrid to send an email to your supervisor (using the sample code you've obtained from the SendGrid documentation). This is designed to send an alert once your analysis is done. You will add your API key and configure the message. 

You will add scheduling to a program so that the analysis is run every day and the automated email will be sent after completion of the analysis, and you will use file operations to save your DataFrame, ensuring you do not overwrite the previous set of data. As you do this, you will add logging messages where appropriate.

As you progress through this lab, you will use Git to manage your project and commit regularly.

## High-Level Tasks
1. **Set up Version Control** using Git.
2. **Data Handling and Preprocessing** of the sports dataset.
3. **Visualization Building and Evaluation** with Python libraries.
4. **API Integration and Error Handling** to set up alert emails and handle cases where the API integration fails.
5. **Scheduling** to automate sending an email on a schedule.
6. **File Operations  Logging** to save and rename files, and logging info-level messages.

7. ### 1. Set Up Version Control
#### Step 1.1: Initialize Git
Initialize a local Git repository for this project where you can store versions of this notebook. This will allow you to track your progress, make commits, and revert changes when needed. 

You can download your work locally by clicking File and then 'Download as' on the menu bar at the top of the notebook, and then specifying your preferred file format (e.g. Notebook (.ipynb)).

If you have not already done so, you may also need to set up your Git environment by running:

`# Add the repo path to git safe.directory`

`!git config --global --add safe.directory /home/jovyan/work/release/C3_M5_PA02_V2`

`# Verify it's added`

`!git config --global --get-all safe.directory`

`!git config --global user.email "you@example.com"`

`!git config --global user.name "Your Name"`

---------

Git commands I ran
import sys
print(sys.executable)
git config --global user.email
git config --global user.name
git init
git add .
git commit -m "Primer commit"
git remote add origin https://github.com/NenHid/submission
git remote -v
git push -u origin master:submissions
git status
git add .
git commit -am "Added data handling and preprocessing steps"
git status # On branch master Your branch is ahead of 'origin/submissions' by 1 commit. (use "git push" to publish your local commits) nothing to commit, working tree clean
git push
