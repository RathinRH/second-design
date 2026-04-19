## Phase 8: Freshers & Project-Based Experience

> [!IMPORTANT]
> **Revised Credit Logic**: To keep it realistic, we will use a **0.5-year credit** per significant project detected, with a maximum cap of **1.5 years** total project credit. This allows freshers to qualify for "Junior" roles (2 years exp) if they have a strong portfolio and some internship experience.

### Backend Updates
- **Resume Entity**: Add `projectCount` field.
- **ResumeParsingService**: Add `countProjects` method to scan for project-related keywords (e.g., "Project:", "GitHub:", "Portfolio").
- **MatchingService**: Apply the revised calculation: `Effective Experience = Actual Years + (Projects * 0.5)`. Capped at 1.5 years bonus.

### Frontend Updates
- **script.js**: Update UI to explicitly show "Project Contribution" to the experience score.
