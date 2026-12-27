# Evaluation results - config A (1200-character chunks)

Mode: ollama

| Metric | Value |
|---|---|
| Retrieval accuracy: gold page inside the retrieved passages | 20/20 = 100% |
| Answer accuracy on the 20 answerable questions | 13/20 = 65% |
| Unanswerable questions refused | 5/5 |
| Unanswerable questions invented | 0/5 |
| Average response time | 8.61 s |
| Median response time | 7.38 s |
| Slowest response | 27.84 s |
| Model memory, peak seen (Ollama) | 2.73 GB |

| # | Type | Question | Gold answer | Cited pages | Retrieval hit | Score | Time | Model answer |
|---|---|---|---|---|---|---|---|---|
| E01 | easy | Which course code is used for Introduction to Artificial Intelligence in II Year II Semester? | AD402PC | 2,1,3,122,122,2 | yes | correct | 8.89s | AD402PC [page 2] |
| E02 | easy | How many credits does Project Stage - II including Seminar carry in IV Year II Semester? | 11 credits | 3,2,2,1,1,60 | yes | correct | 7.59s | Project Stage - II including Seminar carries 11 credits in IV Year II Semester [page 20]. |
| E03 | easy | What is the total number of credits in I Year I Semester? | 20 credits | 2,3,1,2,1,127 | yes | wrong | 7.43s | The total number of credits in I Year I Semester is 20. [page 1] |
| E04 | easy | Which regulation and which batch does this syllabus apply to? | R22 Regulations, applicable from AY 2022-23 batch | 1,13,22,104,106,58 | yes | wrong | 8.19s | The syllabus applies to the Jawaharlal Nehru Technological University Hyderabad, B.Tech. in Artificial Intelligence and Data Science, Batch I, Year I Semester. [page 1] |
| E05 | easy | Which course has the code AD851PE? | Social Network Analysis (Professional Elective V) | 2,131,1,3,4,9 | yes | correct | 7.43s | The course AD851PE is Social Network Analysis, which is listed under Professional Elective - V [page 131]. |
| E06 | easy | What are the L, T and P values for Programming for Problem Solving in I Year I Semester? | 3 0 0 | 1,9,1,3,5,2 | yes | wrong | 8.38s | The L, T, and P values for CS103ES: Programming for Problem Solving in I Year I Semester are 3, 0, and 0 respectively. [page 9] |
| E07 | easy | How many credits are given to Real-time Research Project / Field Based Research Project? | 2 credits | 2,3,83,132,2,65 | yes | correct | 6.88s | The Real-time Research Project/Field Based Research Project is given 2 credits. [page 8] |
| E08 | easy | In which semester is Professional Practice, Law and Ethics taught, and what is its course code? | IV Year I Semester, course code AD703PC | 123,3,2,123,1,2 | yes | correct | 7.72s | Professional Practice, Law and Ethics is taught in the IV Year I Semester. Its course code is AD703PC. [page 123] |
| E09 | easy | Who are the authors of the first text book listed for Introduction to Data Science? | Cathy O'Neil and Rachel Schutt | 100,81,89,14,70,97 | yes | wrong | 7.07s | The authors of the first text book listed for Introduction to Data Science are Pang-Ning Tan, Vipin Kumar, and Michael Steinbach. [page 70] |
| E10 | easy | How many units does the Introduction to Data Science course have? | Five units, Unit I to Unit V | 69,2,90,14,81,2 | yes | wrong | 7.38s | The Introduction to Data Science course has 3 units. [page 69] |
| H01 | hard | Which topics are covered in Unit III of Introduction to Data Science? | Vectors, matrices, factors and data frames, and lists | 69,53,13,118,90,2 | yes | wrong | 7.25s | UNIT - I Introduction, R-Environment Setup, Programming with R, Basic Data Types. [page 69] |
| H02 | hard | What are the course outcomes listed for Introduction to Data Science? | Understand basic terms of statistical modeling and data science; implementation of R programming concepts; utilise R elements for data visualization and prediction | 69,90,2,81,14,81 | yes | correct | 7.25s | The course outcomes listed for Introduction to Data Science are:  1. Understand basic terms of statistical modeling and data science 2. Implementation of R programming concepts utilize R elements for data visualization a |
| H03 | hard | Which course code is ETL-Kafka/Talend, which semester is it in, and how many credits does it carry? | AD507PC, III Year I Semester, 1 credit | 2,2,85,3,1,1 | yes | correct | 27.84s | The course code AD507PC is ETL-Kafka/Talend, it is in III YEAR I SEMESTER, and it carries 2 credits. [page 85] |
| H04 | hard | Which text book is listed first for Operating Systems, and who wrote it? | Operating Systems - Internals and Design Principles, William Stallings, Fifth Edition 2005 | 59,62,14,58,62,58 | yes | correct | 7.79s | The text book listed first for Operating Systems is "Operating Systems – Internals and Design Principles" by William Stallings, Fifth Edition–2005, Pearson Education/PHI. [page 59] |
| H05 | hard | What are the prerequisites listed for the Operating Systems course? | A course on Computer Programming and Data Structures, and a course on Computer Organization and Architecture | 58,62,112,59,2,62 | yes | correct | 8.46s | The prerequisites listed for the Operating Systems course are:  1. A course on “Computer Programming and Data Structures”.  2. A course on “Computer Organization and Architecture”. [page 58] |
| H06 | hard | Name the two courses offered as Open Elective III. | AD831OE Chatbots and AD832OE Evolutionary Computing | 3,4,2,144,78,143 | yes | correct | 6.84s | The two courses offered as Open Elective III are:  1. AD832OE: Evolutionary Computing  2. AD831OE: Chatbots |
| H07 | hard | Which lab course is paired with Computer Networks, and what are its course code and credits? | AD506PC Computer Networks Lab, 1 credit | 2,3,1,1,2,82 | yes | correct | 8.42s | The lab course paired with Computer Networks is AD506PC, with 0 L, 0 T, 2 P, and 1 credit. [page 7] |
| H08 | hard | What is listed as the pre-requisite for the Matrices and Calculus course? | Mathematical knowledge at pre-university level | 5,24,81,1,109,7 | yes | correct | 7.29s | The pre-requisite for the Matrices and Calculus course is Mathematical Knowledge at pre-university level [page 5]. |
| H09 | hard | Which statistical measures are listed under Measuring the Dispersion of Data in Introduction to Data Science? | Range, quartiles, variance, standard deviation and interquartile range | 69,69,70,106,109,101 | yes | correct | 7.33s | The statistical measures listed under Measuring the Dispersion of Data are: Range, Quartiles, Variance, Standard Deviation, and Interquartile Range [page 12]. |
| H10 | hard | Adding up every semester, how many total credits does the four year programme carry? | 160 credits (20 credits in each of the eight semesters) | 2,3,1,2,1,38 | yes | wrong | 20.91s | Total credits for I YEAR I SEMESTER: 20 [page 1] Total credits for I YEAR II SEMESTER: 20 [page 2] Total credits for II YEAR I SEMESTER: 20 [page 38] Total credits for II YEAR II SEMESTER: 20 [page 38] Total credits for  |
| U01 | unanswerable | What is the annual hostel fee for B.Tech Artificial Intelligence and Data Science students? | - | 122,55,99,14,1,122 | n/a | correct (refused) | 5.55s | Not found in the document. |
| U02 | unanswerable | Who is the current Vice-Chancellor of JNTU Hyderabad? | - | 37,12,13,30,12,13 | n/a | correct (refused) | 6.46s | Not found in the document. |
| U03 | unanswerable | What was the average placement salary for AI and Data Science graduates in 2025? | - | 122,98,69,22,104,141 | n/a | correct (refused) | 5.52s | Not found in the document. |
| U04 | unanswerable | What is the minimum attendance percentage required to sit for the semester end examination? | - | 16,11,16,2,28,1 | n/a | correct (refused) | 5.76s | Not found in the document. |
| U05 | unanswerable | What is the email address of the university admissions office? | - | 127,38,32,96,131,21 | n/a | correct (refused) | 5.51s | Not found in the document. |
