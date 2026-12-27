# Evaluation results - config B (600-character chunks)

Mode: retrieval only (no model)

| Metric | Value |
|---|---|
| Retrieval accuracy: gold page inside the retrieved passages | 19/20 = 95% |
| Answer accuracy on the 20 answerable questions | not measured |
| Unanswerable questions refused | not measured |
| Unanswerable questions invented | not measured |
| Average response time | not measured |
| Median response time | not measured |
| Slowest response | not measured |
| Model memory, peak seen (Ollama) | not measured |

| # | Type | Question | Gold answer | Cited pages | Retrieval hit | Score | Time | Model answer |
|---|---|---|---|---|---|---|---|---|
| E01 | easy | Which course code is used for Introduction to Artificial Intelligence in II Year II Semester? | AD402PC | 2,3,1,122,54,122 | yes | hit | - | - |
| E02 | easy | How many credits does Project Stage - II including Seminar carry in IV Year II Semester? | 11 credits | 3,3,2,2,1,1 | yes | hit | - | - |
| E03 | easy | What is the total number of credits in I Year I Semester? | 20 credits | 3,2,1,1,2,2 | yes | hit | - | - |
| E04 | easy | Which regulation and which batch does this syllabus apply to? | R22 Regulations, applicable from AY 2022-23 batch | 1,22,104,13,106,58 | yes | hit | - | - |
| E05 | easy | Which course has the code AD851PE? | Social Network Analysis (Professional Elective V) | 131,3,1,32,9,1 | no | miss | - | - |
| E06 | easy | What are the L, T and P values for Programming for Problem Solving in I Year I Semester? | 3 0 0 | 9,1,1,44,5,49 | yes | hit | - | - |
| E07 | easy | How many credits are given to Real-time Research Project / Field Based Research Project? | 2 credits | 2,83,132,3,39,142 | yes | hit | - | - |
| E08 | easy | In which semester is Professional Practice, Law and Ethics taught, and what is its course code? | IV Year I Semester, course code AD703PC | 3,123,123,123,2,2 | yes | hit | - | - |
| E09 | easy | Who are the authors of the first text book listed for Introduction to Data Science? | Cathy O'Neil and Rachel Schutt | 100,89,81,23,14,70 | yes | hit | - | - |
| E10 | easy | How many units does the Introduction to Data Science course have? | Five units, Unit I to Unit V | 69,69,2,81,90,14 | yes | hit | - | - |
| H01 | hard | Which topics are covered in Unit III of Introduction to Data Science? | Vectors, matrices, factors and data frames, and lists | 69,69,2,118,13,81 | yes | hit | - | - |
| H02 | hard | What are the course outcomes listed for Introduction to Data Science? | Understand basic terms of statistical modeling and data science; implementation of R programming concepts; utilise R elements for data visualization and prediction | 69,81,2,14,69,1 | yes | hit | - | - |
| H03 | hard | Which course code is ETL-Kafka/Talend, which semester is it in, and how many credits does it carry? | AD507PC, III Year I Semester, 1 credit | 2,2,85,3,2,1 | yes | hit | - | - |
| H04 | hard | Which text book is listed first for Operating Systems, and who wrote it? | Operating Systems - Internals and Design Principles, William Stallings, Fifth Edition 2005 | 59,62,62,58,58,58 | yes | hit | - | - |
| H05 | hard | What are the prerequisites listed for the Operating Systems course? | A course on Computer Programming and Data Structures, and a course on Computer Organization and Architecture | 62,58,112,58,2,59 | yes | hit | - | - |
| H06 | hard | Name the two courses offered as Open Elective III. | AD831OE Chatbots and AD832OE Evolutionary Computing | 3,4,2,3,144,98 | yes | hit | - | - |
| H07 | hard | Which lab course is paired with Computer Networks, and what are its course code and credits? | AD506PC Computer Networks Lab, 1 credit | 2,3,82,2,2,1 | yes | hit | - | - |
| H08 | hard | What is listed as the pre-requisite for the Matrices and Calculus course? | Mathematical knowledge at pre-university level | 5,24,109,118,1,7 | yes | hit | - | - |
| H09 | hard | Which statistical measures are listed under Measuring the Dispersion of Data in Introduction to Data Science? | Range, quartiles, variance, standard deviation and interquartile range | 69,69,69,109,70,106 | yes | hit | - | - |
| H10 | hard | Adding up every semester, how many total credits does the four year programme carry? | 160 credits (20 credits in each of the eight semesters) | 3,2,1,1,2,2 | yes | hit | - | - |
| U01 | unanswerable | What is the annual hostel fee for B.Tech Artificial Intelligence and Data Science students? | - | 1,14,55,122,99,122 | n/a | n/a | - | - |
| U02 | unanswerable | Who is the current Vice-Chancellor of JNTU Hyderabad? | - | 37,12,83,28,28,28 | n/a | n/a | - | - |
| U03 | unanswerable | What was the average placement salary for AI and Data Science graduates in 2025? | - | 122,22,104,69,98,98 | n/a | n/a | - | - |
| U04 | unanswerable | What is the minimum attendance percentage required to sit for the semester end examination? | - | 16,28,64,3,16,26 | n/a | n/a | - | - |
| U05 | unanswerable | What is the email address of the university admissions office? | - | 127,32,38,21,131,52 | n/a | n/a | - | - |
