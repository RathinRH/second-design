# Smart Resume Screening & Job Matching System - Project Analysis

## 1. Project Overview
The **Smart Resume Screening & Job Matching System** is a full-stack web application designed to automate the initial screening process of recruitment. It evaluates candidates by comparing their skills and experience against specific job requirements, providing an instant "Accepted" or "Rejected" decision along with a detailed match percentage.

**Core Goal:** To streamline HR processes by filtering candidates based on objective metrics (skills match & experience).

---

## 2. Technology Stack & Architecture

The project follows a classic **Client-Server Architecture**.

### **Backend: Spring Boot (Java)**
*   **Role:** Handles business logic, API endpoints, and database interactions.
*   **Why used:**
    *   **Rapid Development:** Spring Boot's auto-configuration facilitates quick setup.
    *   **REST Support:** Excellent support for building RESTful APIs (`@RestController`).
    *   **Dependency Injection:** Manages components (`Service`, `Repository`) efficiently.
    *   **JPA/Hibernate:** Simplifies database operations with Object-Relational Mapping (ORM).

### **Frontend: HTML, CSS (Tailwind), JavaScript**
*   **Role:** User Interface for inputting data and visualizing results.
*   **Why used:**
    *   **Tailwind CSS:** Provides utility-first classes for building modern, dark-mode designs quickly without writing custom CSS files.
    *   **Vanilla JS:** Lightweight and sufficient for handling API calls (`fetch`) and DOM manipulation for this specific scope.

### **Database: Oracle Database**
*   **Role:** Persistent storage for Jobs and Resumes.
*   **Why used:**
    *   **Enterprise Standard:** Demonstrates readiness to work with large-scale, robust RDBMS systems common in corporate environments.

---

## 3. detailed Logic Flow

### **Step 1: Input (Frontend)**
The user provides three key inputs via the web interface:
1.  **Resume Skills:** A comma-separated string (e.g., "Java, Spring Boot, SQL").
2.  **Experience:** Number of years (e.g., "3").
3.  **Job Role:** Selected from a dropdown (e.g., "Java Developer").

### **Step 2: Processing (Backend - `MatchingService.java`)**
When the user clicks "Check Match", the data is sent to the backend. The `MatchingService` performs the following logic:

1.  **Normalization:**
    *   The system splits the input strings by commas.
    *   It trims whitespace and converts everything to **lowercase** to ensure "Java" matches "java".
    
2.  **Set Operations:**
    *   `Intersection (Matched Skills)`: Identifies skills present in *both* the resume and the job description.
    *   `Difference (Missing Skills)`: Identifies skills present in the job description but *missing* from the resume.

3.  **Scoring Algorithm:**
    *   **Match Percentage** is calculated as:  
        $$ \frac{\text{Count of Matched Skills}}{\text{Count of Required Skills}} \times 100 $$
    
4.  **Experience Validation:**
    *   The system checks if the candidate's experience $\ge$ the job's minimum required experience.

5.  **Final Decision:**
    *   **ACCEPTED:** If `Match Percentage >= 60%` **AND** `Experience Condition Met`.
    *   **REJECTED:** Otherwise.

### **Step 3: Output (Frontend)**
The backend returns a JSON object. The frontend JavaScript (`script.js`) parses this and updates the UI to show:
*   A color-coded Status Badge (Green for Accepted, Red for Rejected).
*   The Match Percentage.
*   Visual "Chips" for both Matched and Missing skills.

---

## 4. Key Components Analysis

### **Backend Components**
*   **`Job.java` / `Resume.java` (Entities):** these classes map directly to database tables (`JOBS`, `RESUMES`) using JPA annotations like `@Entity`, `@Id`, and `@Table`.
*   **`MatchingService.java`:** The "brain" of the application. It contains the pure Java logic for comparing string sets.
*   **`ManualMatchController.java`:** The API entry point. It receives the POST request from the frontend, calls the service, and returns the response.

### **Frontend Components**
*   **`index.html`:** Structure of the page. Uses Semantic HTML.
*   **`matches` (CSS Class):** The app uses a "Dark Mode" aesthetic (`bg-black`, `text-white`) powered by Tailwind, giving it a modern, premium feel.
*   **`fetch()` API:** Used in `script.js` to asynchronously talk to the backend without reloading the page.

---

## 5. Advantages & Disadvantages

### **Advantages**
1.  **Speed:** Instant analysis of a candidate's profile.
2.  **Objectivity:** Removes human bias from the initial keyword screening.
3.  **Scalability:** Can handle thousands of requests per second better than a human recruiter.
4.  **Clarity:** Clearly shows *why* a candidate failed (missing skills).

### **Disadvantages**
1.  **Exact Keyword Matching:** The current logic is strict. "Java 8" might not match "Java" if not handled carefully, though substring matching can mitigate this. It lacks semantic understanding (e.g., distinguishing "Java" from "JavaScript").
2.  **No OCR:** Users have to manually type/paste skills rather than uploading a PDF.
3.  **Simple Boolean Logic:** The 60% threshold is hardcoded, which might not fit all roles.

---

## 6. Applications
*   **Corporate HR:** Integrating into an ATS (Applicant Tracking System) to filter incoming applications.
*   **Job Portals:** Giving candidates feedback on how well they match a job listing before they apply.
*   **Recruitment Agencies:** Quickly shortlisting candidates from their database for specific client requirements.

---

## 7. Future Enhancement Ideas
1.  **Resume Parsing (OCR):** Integrate a library like **Apache Tika** or an AI service to read PDF/Word documents and automatically extract skills.
2.  **AI/NLP Matching:** Use Natural Language Processing (e.g., **Word2Vec**, **BERT**) to understand semantic similarity. For example, understanding that "Spring Boot" implies knowledge of "Java".
3.  **Dynamic Thresholds:** Allow recruiters to set different pass percentages for different job roles.
4.  **User Authentication:** Add login systems for Recruiters (to post jobs) and Candidates (to save profiles).
5.  **Email Notifications:** Automatically email candidates their results.
