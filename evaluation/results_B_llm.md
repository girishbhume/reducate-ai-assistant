# Evaluation results - config B (600-character chunks)

Mode: ollama

| Metric | Value |
|---|---|
| Retrieval accuracy: gold page inside the retrieved passages | 19/20 = 95% |
| Answer accuracy on the 20 answerable questions | 13/20 = 65% |
| Unanswerable questions refused | 5/5 |
| Unanswerable questions invented | 0/5 |
| Average response time | 6.66 s |
| Median response time | 6.45 s |
| Slowest response | 11.19 s |
| Model memory, peak seen (Ollama) | 2.73 GB |

| # | Type | Question | Gold answer | Cited pages | Retrieval hit | Score | Time | Model answer |
|---|---|---|---|---|---|---|---|---|
| E01 | easy | Which course code is used for Introduction to Artificial Intelligence in II Year II Semester? | AD402PC | 2,3,1,122,54,122 | yes | correct | 6.20s | AD402PC [page 54]. |
| E02 | easy | How many credits does Project Stage - II including Seminar carry in IV Year II Semester? | 11 credits | 3,3,2,2,1,1 | yes | correct | 6.08s | Project Stage - II including Seminar carries 11 credits in IV Year II Semester [page 3]. |
| E03 | easy | What is the total number of credits in I Year I Semester? | 20 credits | 3,2,1,1,2,2 | yes | wrong | 6.01s | The total number of credits in I Year I Semester is 20. [page 1] |
| E04 | easy | Which regulation and which batch does this syllabus apply to? | R22 Regulations, applicable from AY 2022-23 batch | 1,22,104,13,106,58 | yes | wrong | 7.10s | The syllabus applies to Jawaharlal Nehru Technological University, Hyderabad, B.Tech. in Artificial Intelligence and Data Science, Batch I, Year I Semester. [page 1] |
| E05 | easy | Which course has the code AD851PE? | Social Network Analysis (Professional Elective V) | 131,3,1,32,9,1 | no | correct | 7.33s | The course code AD851PE is for SOCIAL NETWORK ANALYSIS (Professional Elective – V) B.Tech. IV Year II Sem. [page 131]. |
| E06 | easy | What are the L, T and P values for Programming for Problem Solving in I Year I Semester? | 3 0 0 | 9,1,1,44,5,49 | yes | wrong | 6.45s | The L, T, and P values for CS103ES: Programming for Problem Solving in I Year I Semester are 0, 0, and 0 respectively. [page 1] |
| E07 | easy | How many credits are given to Real-time Research Project / Field Based Research Project? | 2 credits | 2,83,132,3,39,142 | yes | correct | 6.70s | The Real-time Research Project/Field Based Research Project course is given 2 credits. [page 8] |
| E08 | easy | In which semester is Professional Practice, Law and Ethics taught, and what is its course code? | IV Year I Semester, course code AD703PC | 3,123,123,123,2,2 | yes | correct | 6.55s | Professional Practice, Law and Ethics is taught in the IV Year I Semester, and its course code is AD703PC. [page 123] |
| E09 | easy | Who are the authors of the first text book listed for Introduction to Data Science? | Cathy O'Neil and Rachel Schutt | 100,89,81,23,14,70 | yes | wrong | 5.64s | Not found in the document. |
| E10 | easy | How many units does the Introduction to Data Science course have? | Five units, Unit I to Unit V | 69,69,2,81,90,14 | yes | wrong | 5.73s | The Introduction to Data Science course has 2 units. [page 69] |
| H01 | hard | Which topics are covered in Unit III of Introduction to Data Science? | Vectors, matrices, factors and data frames, and lists | 69,69,2,118,13,81 | yes | wrong | 6.63s | Unit III of Introduction to Data Science covers the following topics: Statistical Inference - Populations and samples - Statistical modeling, probability distributions, fitting a model – Over fitting. [page 69] |
| H02 | hard | What are the course outcomes listed for Introduction to Data Science? | Understand basic terms of statistical modeling and data science; implementation of R programming concepts; utilise R elements for data visualization and prediction | 69,81,2,14,69,1 | yes | correct | 7.54s | The course outcomes listed for Introduction to Data Science are:  - Understand basic terms of statistical modeling and data science  - Implementation of R programming concepts utilize R elements for data visualization an |
| H03 | hard | Which course code is ETL-Kafka/Talend, which semester is it in, and how many credits does it carry? | AD507PC, III Year I Semester, 1 credit | 2,2,85,3,2,1 | yes | correct | 7.07s | AD507PC is the course code for ETL-Kafka/Talend, it is in III YEAR I SEMESTER, and it carries 3 credits [page 2] and [page 85]. |
| H04 | hard | Which text book is listed first for Operating Systems, and who wrote it? | Operating Systems - Internals and Design Principles, William Stallings, Fifth Edition 2005 | 59,62,62,58,58,58 | yes | correct | 7.56s | The text book listed first for Operating Systems is "Operating Systems - Internals and Design Principles" by William Stallings, Fifth Edition–2005, Pearson Education/PHI. [page 59] |
| H05 | hard | What are the prerequisites listed for the Operating Systems course? | A course on Computer Programming and Data Structures, and a course on Computer Organization and Architecture | 62,58,112,58,2,59 | yes | correct | 7.39s | The prerequisites listed for the Operating Systems course (AD404PC) are:  1. A course on “Computer Programming and Data Structures”.  2. A course on “Computer Organization and Architecture”. |
| H06 | hard | Name the two courses offered as Open Elective III. | AD831OE Chatbots and AD832OE Evolutionary Computing | 3,4,2,3,144,98 | yes | correct | 5.75s | AD832OE: Evolutionary Computing and AD831OE: Chatbots [page 4]. |
| H07 | hard | Which lab course is paired with Computer Networks, and what are its course code and credits? | AD506PC Computer Networks Lab, 1 credit | 2,3,82,2,2,1 | yes | correct | 7.35s | AD506PC: COMPUTER NETWORKS LAB is paired with Computer Networks, and its course code is AD506PC, with 3 credits. [page 82] |
| H08 | hard | What is listed as the pre-requisite for the Matrices and Calculus course? | Mathematical knowledge at pre-university level | 5,24,109,118,1,7 | yes | correct | 6.11s | The pre-requisite for the Matrices and Calculus course is Mathematical Knowledge at pre-university level [page 5]. |
| H09 | hard | Which statistical measures are listed under Measuring the Dispersion of Data in Introduction to Data Science? | Range, quartiles, variance, standard deviation and interquartile range | 69,69,69,109,70,106 | yes | correct | 7.16s | The statistical measures listed under Measuring the Dispersion of Data are: Range, Quartiles, Variance, Standard Deviation, and Interquartile Range. [page 69] |
| H10 | hard | Adding up every semester, how many total credits does the four year programme carry? | 160 credits (20 credits in each of the eight semesters) | 3,2,1,1,2,2 | yes | wrong | 11.19s | Total credits for IV YEAR I SEMESTER = 14 Total credits for IV YEAR II SEMESTER = 20 Total credits for III YEAR I SEMESTER = 20 Total credits for III YEAR II SEMESTER = 20 Total credits for II YEAR I SEMESTER = 20 Total  |
| U01 | unanswerable | What is the annual hostel fee for B.Tech Artificial Intelligence and Data Science students? | - | 1,14,55,122,99,122 | n/a | correct (refused) | 5.45s | Not found in the document. |
| U02 | unanswerable | Who is the current Vice-Chancellor of JNTU Hyderabad? | - | 37,12,83,28,28,28 | n/a | correct (refused) | 6.07s | Not found in the document. |
| U03 | unanswerable | What was the average placement salary for AI and Data Science graduates in 2025? | - | 122,22,104,69,98,98 | n/a | correct (refused) | 5.73s | Not found in the document. |
| U04 | unanswerable | What is the minimum attendance percentage required to sit for the semester end examination? | - | 16,28,64,3,16,26 | n/a | correct (refused) | 5.91s | Not found in the document. |
| U05 | unanswerable | What is the email address of the university admissions office? | - | 127,32,38,21,131,52 | n/a | correct (refused) | 5.78s | Not found in the document. |
