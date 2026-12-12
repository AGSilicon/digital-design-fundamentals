# Maintaining the course website

Edit the chapter's `README.md` in its numbered folder. To edit from the published website, select the pencil icon on a chapter page. GitHub will open that same source file. Use Markdown headings, tables and fenced code blocks. Store any new diagram in `images/` and link to it from a chapter with `![Description](../images/file.svg)`. GitHub and the website both display the image.

## Publish on GitHub Pages

The repository owner can select **Settings → Pages → Build and deployment → Source → GitHub Actions**. Merge the website files into `main`, or run **Actions → Course website → Run workflow** on `main` after selecting the source. Subsequent edits merged into `main` rebuild and deploy the website. Pull requests run a build check.

The expected address is <https://agsilicon.github.io/digital-design-fundamentals/>. The Actions deployment gives the actual URL. If publishing from a fork, update `site_url` and `repo_url` in `mkdocs.yml` first.

## Build locally

```sh
python -m pip install -r requirements-docs.txt
python scripts/course.py build
python scripts/course.py serve
```

Open <http://127.0.0.1:8000/> after starting the server. Restart the server after editing source Markdown or diagrams to refresh the staged copy. The build places the static site in `site/`, which can also be deployed to another static host.

## Regenerate diagrams

Most diagrams can be edited in `scripts/diagrams.py`. Install Graphviz (`dot`) and `schemdraw==0.21`, then run `python scripts/diagrams.py`. Commit the updated SVGs from `images/` along with the diagram source. The website build uses the committed SVGs.


## Maintain visuals and browser exercises

Use the [course visual plan](visual-plan.md) to find each figure’s placement, prompt, and source. Generate the guided-lesson SVGs with `python scripts/lesson_visuals.py` and commit them with their source. Browser exercises use `assets/learning-labs.js` and are placed with a `data-digital-lab` element directly after the explanation they practice. Give each exercise an equivalent paper prompt so the Markdown is useful on GitHub too.
