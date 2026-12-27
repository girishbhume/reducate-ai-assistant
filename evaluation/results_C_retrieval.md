# Evaluation results - config C (1200-character chunks, page heading added to every chunk), retrieval only (no model)

| Metric | Value |
|---|---|
| Accuracy on the 20 answerable questions | 18/20 = 90% |
| Refused the 5 unanswerable questions | not measured |
| Made something up on unanswerable questions | not measured |
| Retrieval found the gold page | 18/20 = 90% |
| Average response time | 0.00 s |
| Median response time | 0.00 s |
| Slowest response | 0.00 s |
| Model memory (Ollama, peak seen) | n/a |

| # | Type | Question | Gold answer | Cited pages | Retrieval hit | Score | Time | Model answer |
|---|---|---|---|---|---|---|---|---|
| E01 | easy | Which course code is used for Introduction to Artificial Intelligence in II Year II Semester? | AD402PC | 2,1,3,122 | yes | hit | 0.00s |  |
| E02 | easy | How many credits does Project Stage - II including Seminar carry in IV Year II Semester? | 11 credits | 3,2,2,1 | yes | hit | 0.00s |  |
| E03 | easy | What is the total number of credits in I Year I Semester? | 20 credits | 2,3,2,1 | yes | hit | 0.00s |  |
| E04 | easy | Which regulation and which batch does this syllabus apply to? | R22 Regulations, applicable from AY 2022-23 batch | 1,13,22,104 | yes | hit | 0.00s |  |
| E05 | easy | Which course has the code AD851PE? | Social Network Analysis (Professional Elective V) | 131,2,1,3 | no | miss | 0.00s |  |
| E06 | easy | What are the L, T and P values for Programming for Problem Solving in I Year I Semester? | 3 0 0 | 1,9,3,16 | yes | hit | 0.00s |  |
| E07 | easy | How many credits are given to Real-time Research Project / Field Based Research Project? | 2 credits | 2,3,83,132 | yes | hit | 0.00s |  |
| E08 | easy | In which semester is Professional Practice, Law and Ethics taught, and what is its course code? | IV Year I Semester, course code AD703PC | 123,3,123,2 | yes | hit | 0.00s |  |
| E09 | easy | Who are the authors of the first text book listed for Introduction to Data Science? | Cathy O'Neil and Rachel Schutt | 81,14,100,97 | no | miss | 0.00s |  |
| E10 | easy | How many units does the Introduction to Data Science course have? | Five units, Unit I to Unit V | 69,81,81,14 | yes | hit | 0.00s |  |
| H01 | hard | Which topics are covered in Unit III of Introduction to Data Science? | Vectors, matrices, factors and data frames, and lists | 69,118,53,13 | yes | hit | 0.00s |  |
| H02 | hard | What are the course outcomes listed for Introduction to Data Science? | Understand basic terms of statistical modeling and data science; implementation of R programming concepts; utilise R elements for data visualization and prediction | 69,81,81,90 | yes | hit | 0.00s |  |
| H03 | hard | Which course code is ETL-Kafka/Talend, which semester is it in, and how many credits does it carry? | AD507PC, III Year I Semester, 1 credit | 2,2,85,3 | yes | hit | 0.00s |  |
| H04 | hard | Which text book is listed first for Operating Systems, and who wrote it? | Operating Systems - Internals and Design Principles, William Stallings, Fifth Edition 2005 | 59,62,14,58 | yes | hit | 0.00s |  |
| H05 | hard | What are the prerequisites listed for the Operating Systems course? | A course on Computer Programming and Data Structures, and a course on Computer Organization and Architecture | 58,62,112,59 | yes | hit | 0.00s |  |
| H06 | hard | Name the two courses offered as Open Elective III. | AD831OE Chatbots and AD832OE Evolutionary Computing | 3,144,2,4 | yes | hit | 0.00s |  |
| H07 | hard | Which lab course is paired with Computer Networks, and what are its course code and credits? | AD506PC Computer Networks Lab, 1 credit | 2,3,1,1 | yes | hit | 0.00s |  |
| H08 | hard | What is listed as the pre-requisite for the Matrices and Calculus course? | Mathematical knowledge at pre-university level | 5,24,81,109 | yes | hit | 0.00s |  |
| H09 | hard | Which statistical measures are listed under Measuring the Dispersion of Data in Introduction to Data Science? | Range, quartiles, variance, standard deviation and interquartile range | 69,69,70,106 | yes | hit | 0.00s |  |
| H10 | hard | Adding up every semester, how many total credits does the four year programme carry? | 160 credits (20 credits in each of the eight semesters) | 2,3,2,1 | yes | hit | 0.00s |  |
| U01 | unanswerable | What is the annual hostel fee for B.Tech Artificial Intelligence and Data Science students? | - | 122,14,55,99 | n/a | n/a | 0.00s |  |
| U02 | unanswerable | Who is the current Vice-Chancellor of JNTU Hyderabad? | - | 37,1,12,13 | n/a | n/a | 0.00s |  |
| U03 | unanswerable | What was the average placement salary for AI and Data Science graduates in 2025? | - | 122,22,104,98 | n/a | n/a | 0.00s |  |
| U04 | unanswerable | What is the minimum attendance percentage required to sit for the semester end examination? | - | 16,11,2,16 | n/a | n/a | 0.00s |  |
| U05 | unanswerable | What is the email address of the university admissions office? | - | 127,38,32,96 | n/a | n/a | 0.00s |  |
