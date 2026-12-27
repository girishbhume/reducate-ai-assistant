# Evaluation results - config C (1200-character chunks, page heading added to every chunk)

Mode: ollama

| Metric | Value |
|---|---|
| Retrieval accuracy: gold page inside the retrieved passages | 19/20 = 95% |
| Answer accuracy on the 20 answerable questions | 14/20 = 70% |
| Unanswerable questions refused | 5/5 |
| Unanswerable questions invented | 0/5 |
| Average response time | 7.58 s |
| Median response time | 7.38 s |
| Slowest response | 13.12 s |
| Model memory, peak seen (Ollama) | 2.73 GB |

| # | Type | Question | Gold answer | Cited pages | Retrieval hit | Score | Time | Model answer |
|---|---|---|---|---|---|---|---|---|
| E01 | easy | Which course code is used for Introduction to Artificial Intelligence in II Year II Semester? | AD402PC | 2,1,3,122,122,2 | yes | correct | 8.26s | AD402PC [page 2]. |
| E02 | easy | How many credits does Project Stage - II including Seminar carry in IV Year II Semester? | 11 credits | 3,2,2,1,1,60 | yes | correct | 9.15s | Project Stage - II including Seminar carries 11 credits in IV Year II Semester [page 20]. |
| E03 | easy | What is the total number of credits in I Year I Semester? | 20 credits | 2,3,2,1,1,127 | yes | wrong | 7.88s | The total number of credits in I Year I Semester is 20. [page 1] |
| E04 | easy | Which regulation and which batch does this syllabus apply to? | R22 Regulations, applicable from AY 2022-23 batch | 1,13,22,104,106,58 | yes | correct | 8.99s | The syllabus applies to the Jawaharlal Nehru Technological University Hyderabad, B.Tech. in Artificial Intelligence and Data Science, Batch I, Year I, Semester. The regulation is R22 Regulations, applicable from AY 2022- |
| E05 | easy | Which course has the code AD851PE? | Social Network Analysis (Professional Elective V) | 131,2,1,3,131,9 | no | correct | 7.65s | The course code AD851PE is for the course "Social Network Analysis (Professional Elective – V)" [page 131]. |
| E06 | easy | What are the L, T and P values for Programming for Problem Solving in I Year I Semester? | 3 0 0 | 1,9,3,16,16,2 | yes | wrong | 7.30s | L = 3, T = 0, P = 3 [page 9] |
| E07 | easy | How many credits are given to Real-time Research Project / Field Based Research Project? | 2 credits | 2,3,83,132,39,2 | yes | wrong | 6.78s | The Real-time Research Project/Field Based Research Project course is given 4 credits. [page 8] |
| E08 | easy | In which semester is Professional Practice, Law and Ethics taught, and what is its course code? | IV Year I Semester, course code AD703PC | 123,3,123,2,2,123 | yes | correct | 7.70s | Professional Practice, Law and Ethics is taught in the IV Year I Semester. Its course code is AD703PC. [page 123] |
| E09 | easy | Who are the authors of the first text book listed for Introduction to Data Science? | Cathy O'Neil and Rachel Schutt | 81,14,100,97,89,70 | yes | wrong | 7.38s | The first text book listed for Introduction to Data Science is "R for Data Science: Import, Tidy, Transform, Visualize, and Model Data" by Hadley Wickham and Garrett Grolemund. [page 81] |
| E10 | easy | How many units does the Introduction to Data Science course have? | Five units, Unit I to Unit V | 69,81,81,14,90,2 | yes | wrong | 7.12s | The Introduction to Data Science course has 2 units. [page 69] |
| H01 | hard | Which topics are covered in Unit III of Introduction to Data Science? | Vectors, matrices, factors and data frames, and lists | 69,118,53,13,81,69 | yes | correct | 7.38s | Unit III of Introduction to Data Science covers the following topics: Vectors, Matrices, Arrays, Factors, Data Frames, and Lists. [page 69] |
| H02 | hard | What are the course outcomes listed for Introduction to Data Science? | Understand basic terms of statistical modeling and data science; implementation of R programming concepts; utilise R elements for data visualization and prediction | 69,81,81,90,14,2 | yes | correct | 8.40s | The course outcomes listed for Introduction to Data Science are:  - Understand basic terms of statistical modeling and data science  - Implementation of R programming concepts utilize R elements for data visualization an |
| H03 | hard | Which course code is ETL-Kafka/Talend, which semester is it in, and how many credits does it carry? | AD507PC, III Year I Semester, 1 credit | 2,2,85,3,85,1 | yes | correct | 8.29s | AD507PC: ETL-KAFKA/TALEND is in II YEAR II SEMESTER and it carries 2 credits. [page 2] [page 85] |
| H04 | hard | Which text book is listed first for Operating Systems, and who wrote it? | Operating Systems - Internals and Design Principles, William Stallings, Fifth Edition 2005 | 59,62,14,58,62,58 | yes | correct | 8.01s | The text book listed first for Operating Systems is "Operating Systems – Internals and Design Principles" by William Stallings, Fifth Edition–2005, Pearson Education/PHI. [page 59] |
| H05 | hard | What are the prerequisites listed for the Operating Systems course? | A course on Computer Programming and Data Structures, and a course on Computer Organization and Architecture | 58,62,112,59,62,2 | yes | correct | 8.18s | The prerequisites listed for the Operating Systems course are:  1. A course on “Computer Programming and Data Structures”.  2. A course on “Computer Organization and Architecture”. [page 58] |
| H06 | hard | Name the two courses offered as Open Elective III. | AD831OE Chatbots and AD832OE Evolutionary Computing | 3,144,2,4,143,100 | yes | correct | 6.98s | AD832OE: Evolutionary Computing and AD831OE: Chatbots are the two courses offered as Open Elective III. [page 144] and [page 143]. |
| H07 | hard | Which lab course is paired with Computer Networks, and what are its course code and credits? | AD506PC Computer Networks Lab, 1 credit | 2,3,1,1,82,2 | yes | correct | 6.94s | The lab course paired with Computer Networks is AD506PC, with credits of 1. |
| H08 | hard | What is listed as the pre-requisite for the Matrices and Calculus course? | Mathematical knowledge at pre-university level | 5,24,81,109,1,5 | yes | correct | 7.53s | The pre-requisite for the Matrices and Calculus course is Mathematical Knowledge at pre-university level [page 5]. |
| H09 | hard | Which statistical measures are listed under Measuring the Dispersion of Data in Introduction to Data Science? | Range, quartiles, variance, standard deviation and interquartile range | 69,69,70,106,109,101 | yes | correct | 7.00s | Range, Quartiles, Variance, Standard Deviation, and Interquartile Range [page 69]. |
| H10 | hard | Adding up every semester, how many total credits does the four year programme carry? | 160 credits (20 credits in each of the eight semesters) | 2,3,2,1,1,38 | yes | wrong | 13.12s | Total credits for I YEAR I SEMESTER: 20 [page 1] Total credits for I YEAR II SEMESTER: 20 [page 2] Total credits for II YEAR I SEMESTER: 20 [page 3] Total credits for II YEAR II SEMESTER: 20 [page 2] Total credits for II |
| U01 | unanswerable | What is the annual hostel fee for B.Tech Artificial Intelligence and Data Science students? | - | 122,14,55,99,1,122 | n/a | correct (refused) | 5.68s | Not found in the document. |
| U02 | unanswerable | Who is the current Vice-Chancellor of JNTU Hyderabad? | - | 37,1,12,13,30,12 | n/a | correct (refused) | 6.14s | Not found in the document. |
| U03 | unanswerable | What was the average placement salary for AI and Data Science graduates in 2025? | - | 122,22,104,98,69,81 | n/a | correct (refused) | 5.56s | Not found in the document. |
| U04 | unanswerable | What is the minimum attendance percentage required to sit for the semester end examination? | - | 16,11,2,16,3,2 | n/a | correct (refused) | 6.29s | Not found in the document. |
| U05 | unanswerable | What is the email address of the university admissions office? | - | 127,38,32,131,96,21 | n/a | correct (refused) | 5.75s | Not found in the document. |
