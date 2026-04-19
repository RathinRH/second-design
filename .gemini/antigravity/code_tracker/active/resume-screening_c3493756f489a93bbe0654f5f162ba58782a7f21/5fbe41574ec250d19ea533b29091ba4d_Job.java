çpackage com.resume.resumescreening.entity;

import jakarta.persistence.*;

@Entity
@Table(name = "JOBS")
public class Job {

    @Id
    @GeneratedValue(strategy = GenerationType.IDENTITY)
    private Long id;

    private String title;

    private String requiredSkills;

    private Integer minExperience; // nullable

    public Long getId() {
        return id;
    }

    public void setId(Long id) {
        this.id = id;
    }

    public String getTitle() {
        return title;
    }

    public void setTitle(String title) {
        this.title = title;
    }

    public String getRequiredSkills() {
        return requiredSkills;
    }

    public void setRequiredSkills(String requiredSkills) {
        this.requiredSkills = requiredSkills;
    }

    public Integer getMinExperience() {
        return minExperience;
    }

    public void setMinExperience(Integer minExperience) {
        this.minExperience = minExperience;
    }
}
ç"(c3493756f489a93bbe0654f5f162ba58782a7f212­file:///c:/Users/Rathindra/Desktop/Project/Smart%20Resume%20Screening%20&%20Job%20Matching%20System/resume-screening/src/main/java/com/resume/resumescreening/entity/Job.java:tfile:///c:/Users/Rathindra/Desktop/Project/Smart%20Resume%20Screening%20&%20Job%20Matching%20System/resume-screening