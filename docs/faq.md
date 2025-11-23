# FAQ 

to be updated as questions are asked more frequently

- To configure podman for use with gpus, follow instructions here [https://podman-desktop.io/docs/podman/gpu](https://podman-desktop.io/docs/podman/gpu)

- Can we get a pdf viewing tool? I see the Anthropic API supports this
    - Unfortunately the customer we are currently building environments for does not support pdf document tool results, even though the anthropic API allows submitting pdfs as documents. Tool results can only be images or text. So, for now, if you want the model to view pdfs, give it access to the view_image_file tool and something like ImageMagick, and direct it to convert the pdf to images before viewing (this works pretty well). 

    - There is also [this tool](https://preference-model.slack.com/archives/C09L8NLSPNW/p1762038269683439) to convert pdfs to mds for the model to use


- My terminal formatting is all messed up after running pm_env, what happened?
    - this is a known issue. You can run `reset` , or `tty sane` , or just close and reopen terminal. 


- Ctrl-c stopped working in terminal, why?
    - This is a known issue, run `reset` and ctrl-c should work again. You can also just close terminal if you want to kill the process and ctrl-c doesn’t work


- Can I make a task more difficult by restricting the time and/or number of steps the model has to solve the problem?
    - You can definitely restrict the number of steps and/or time the model has to solve a problem. However in general you should give it enough time so that it can at least completely explore one solution method - we are trying to find tasks that the models fail at even when they are operating at their full capabilities, as opposed to finding ones that they fail at because we have only given them a small amount of time/resources to solve them. 


- The model does not see the docstring for my tool, why?
    - Docstrings cannot be f-strings. If your docstring isn’t a string literal, you need to set it dynamically, see the bash tool for an example.


- How do I pull updates to `pm_env` into my environment repo?
    - `git remote add upstream git@github.com:preferencemodel/pm_env` 

    - `git config pull.rebase false` 

    - `git pull --allow-unrelated-histories upstream main `

    - then resolve merge conflicts. The below commands can be helpful
        - `git checkout --theirs <list of filenames you haven't changed>`

        - `git add <same as above>`

        - then just manually merge the files that you have worked on



- How do I view files that the student creates?
    - One method is to copy any files you want to view into the `out` directory where the transcripts are saved. I.e. your judge can copy the model’s solutions here (renaming them so each run’s solution has a different filename), and then you will be able to inspect them later.
        - This thread has files with an example of how to do this: [https://preference-model.slack.com/archives/C09L8NLSPNW/p1763084622826189?thread_ts=1763084466.778539&cid=C09L8NLSPNW](https://preference-model.slack.com/archives/C09L8NLSPNW/p1763084622826189?thread_ts=1763084466.778539&cid=C09L8NLSPNW)


    - Another method is to keep the containers running after the student has finished. You can do this by removing the `'--rm'` options to the docker/podman run command in  `src/pm_env/terminal/app.py` (or `src/pm_env/entrypoints_legacy.py` if you are using the dashboard).
        - `podman ps` to list containers and get the container id

        - `podman commit --change ENTRYPOINT=bash <stopped_container_id> localhost:copy1` to update the container with a new entrypoint (bash instead of pm_env)

        - `podman run -it --tty localhost:copy1` to run the changed container



- Installing torch installs a bunch of Nvidia packages even if I am only using the cpu, and it takes forever. How can I speed this up?
    - Instructions for how to do this are in the [MNIST-RL-Env-Tutorial](mnist-rl-env-tutorial.md) doc.

    - More discussion is in the thread here: [https://preference-model.slack.com/archives/C09L8NLSPNW/p1763393060736119?thread_ts=1763137381.936629&cid=C09L8NLSPNW](https://preference-model.slack.com/archives/C09L8NLSPNW/p1763393060736119?thread_ts=1763137381.936629&cid=C09L8NLSPNW)



