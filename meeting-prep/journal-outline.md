# A State-of-the-Practice Study of Robotics Software for Motion Planning and Simulation

Journal article outline

## 1. Introduction

Robotics researchers use motion planning and simulation (MPS) software to reproduce experiments and test systems in simulation before deploying them on physical robots. We ask how MPS projects document, test, and maintain the software these experiments depend on. We follow earlier studies of medical imaging and Lattice Boltzmann method (LBM) software. Our scope includes open-source simulators, physics and dynamics libraries, motion-planning and manipulation software, and supporting middleware. Each package must have enough public evidence for us to apply the same measures.

**Research questions**

1. **RQ1.** Which MPS packages meet the study's selection criteria? (Section 3)
2. **RQ2.** How do the selected packages rank across the nine measured software qualities? (Section 4)
3. **RQ3.** How closely does the overall quality ranking match the ranking by stars for the 27 selected packages on GitHub? (Section 5)
4. **RQ4.** Which recommended artifacts do MPS projects publish, and how do their frequencies compare with those reported for medical imaging and LBM software? (Section 6)
5. **RQ5.** How does the use of development tools in MPS projects compare with what earlier studies found in other domains? (Section 7)
6. **RQ6.** Which development processes do MPS projects document, and how do participants’ descriptions of their work compare with accounts from other research software domains? (Section 8)
7. **RQ7.** What pain points do participating MPS developers report? (Section 9)
8. **RQ8.** How do these pain points compare with those reported in the medical imaging and LBM studies? (Section 9)
9. **RQ9.** Which software engineering practices could address the gaps observed in MPS repositories or the difficulties reported by participating developers? (Section 10, pending discussion)



## 2. Methodology

This section covers how we found and screened candidate packages, where domain experts contributed, and how we identified features the packages share. We used surface checks to assess four of the nine qualities (reliability, robustness, usability, and understandability). The remaining five are installability, correctness and verifiability, maintainability, reusability, and visibility and transparency. The [Domain X methodology](https://arxiv.org/abs/2110.11575) defines these terms. The Analytic Hierarchy Process (AHP) uses the impression scores to assign each package a priority for each quality. We give the nine qualities equal weight in the overall ranking.

The developer study covers recruitment, ethics clearance and confidential semi-structured interviews, and an anonymous online survey. We grouped interview and free-text responses by question, then identified recurring themes in the answers. For closed questions, each count is reported alongside the number of people who answered that item. The MPS study included four interviews and twelve survey responses. All twelve survey responses came in between 3 and 14 August 2026. A later study of neural-network software reused the survey link, and we excluded its responses. Comments from MPS participants about packages outside the measured set provide context.

## 3. Open-Source MPS Software in Scope

We started with 294 candidate names. A package had to appear in at least four sources to pass the first screen. We then checked scope, open-source availability, whether the package could be measured, and its maintenance history. Inactivity alone did not disqualify a package. The 28 selected packages (RQ1) fall into three sub-families according to their roles in MPS workflows. The commonality analysis identifies the capabilities they share, the features that vary, and the parameters that describe that variation.

## 4. Which Projects Follow Best Practices?

The AHP ranking shows how the 28 packages compare across the nine qualities (RQ2). The three sub-families had similar average scores. Within each group, scores varied much more widely. To check how sensitive the ordering was, we recalculated the ranking 1,000 times with random changes of up to 10% in the impression scores.

## 5. Quality Ranking and GitHub Stars

Gazebo ranks first on measured quality and 17th by GitHub stars (RQ3). Its star count covers the current repository and misses stars accumulated before the project reorganized its repositories. Repository age and audience also matter when comparing star counts. The quality ranking includes all 28 packages. For the 27 packages hosted on GitHub, we compare each package’s quality rank with its rank by star count. ODE is hosted on Bitbucket, which reports watchers.

## 6. Recommended Artifacts in MPS Projects

We compare the artifacts recommended in research software guidelines with what MPS projects publish (RQ4). Of the 26 recommended artifacts, 21 were each published by more than 67% of the MPS projects. For example, 25 of the 28 packages had an explicit coding standard (89%), compared with 10% in the medical imaging study and 13% in the LBM study. For artifacts outside the original measurement template, we also checked each project’s repository and official documentation site. We found written test plans for 8 of the 28 packages, roadmaps for 7, and FAQs for 16.

We use the medical imaging study’s nine guidelines to compare all three domains. Two newer publications provide context for the comparison. The [2026 English edition of the GI and de-RSE guideline](https://www.se-rwth.de/publications/GI-and-DE-RSE-template-guideline-for-the-efficient-development-of-research-software.pdf) covers requirements, coding conventions, and a test concept that can specify which tests to run. [Fritz et al. (2025)](https://doi.org/10.14279/eceasst.v83.2622) discuss automated tests, documentation, and continuous integration. We count a document as a test plan if it specifies what is tested, how the tests are run, or the expected coverage.

## 7. Development Tools Across Domains

We use repository records to compare tools for version control, issue tracking, builds, testing, continuous integration, and documentation (RQ5). Survey respondents also described the tools they used to track issues and manage work.

## 8. Principles, Processes, and Methodologies Across Domains

Of the 28 repositories, 25 show evidence of a defined development process, 26 provide guidance on contributions or code review, and 27 publish release notes (RQ6). One interviewee described a team whose strategic and technical committees set priorities on a six-month cycle. On a second team, senior developers chose their own work, but each change required two independent reviewers. The LBM study describes lead developers coordinating work and teams using informal review.

Some MPS survey respondents selected “ad hoc” yet described regular planning meetings or decisions made by module leads. The interviews did not cover release management, so we relied on repository records for that comparison.

## 9. Developer Pain Points

Three of the four interviewees described a difficulty, as did eight of the ten survey respondents who answered the pain-point question (RQ7). Developers described shortages of time and staff, trouble attracting users, and costly code reviews. Some also raised concerns about changing the architecture or verifying an integrated system. Limited development time and concerns about correctness also appear in the medical imaging and LBM studies (RQ8). One participant accounted for seven of the ten interview entries on pain points. These accounts illustrate what happened in particular projects and give little basis for estimating how common each difficulty is.

## 10. Recommendations

Pending

## 11. Threats to Validity

We group the limitations under reliability, construct validity, internal validity, and external validity. For the rankings, the main concerns are how we found the open-source packages, what their public records show, how assessors assigned impression scores, the equal weights given to the nine qualities, and differences among sub-families. The developer accounts cover 12 of the 28 packages. The response rate was about 3%, and some participants skipped questions. Both instruments covered the same topics, but most survey questions offered fixed choices. Interviewers could ask follow-up questions. Participants also had to recall past events.

Most repository measurements come from May 2026. We collected ODE’s Bitbucket metrics in July. The comparison studies measured their packages earlier, and developers sometimes described practices from an earlier period. Changes in how teams work, including their use of AI coding tools, may limit what these observations can tell us about current practice. A future study could automate factual checks and leave judgement-based scoring to researchers. Faster collection would make it easier to measure packages in different domains over the same period.

## 12. Conclusions

Pending
