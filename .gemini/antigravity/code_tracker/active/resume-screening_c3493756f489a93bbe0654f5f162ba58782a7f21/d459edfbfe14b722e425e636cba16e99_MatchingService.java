¡package com.resume.resumescreening.service;

import java.util.HashMap;
import java.util.HashSet;
import java.util.LinkedHashMap;
import java.util.Map;
import java.util.Set;

import org.springframework.stereotype.Service;

import com.resume.resumescreening.entity.Job;
import com.resume.resumescreening.entity.Resume;

@Service
public class MatchingService {

    private static final Map<String, Set<String>> SEMANTIC_MAP = new HashMap<>();

    static {
        SEMANTIC_MAP.put("spring boot", Set.of("java", "spring", "backend"));
        SEMANTIC_MAP.put("react", Set.of("javascript", "frontend", "web"));
        SEMANTIC_MAP.put("angular", Set.of("javascript", "typescript", "frontend"));
        SEMANTIC_MAP.put("python", Set.of("data science", "machine learning", "backend"));
        SEMANTIC_MAP.put("django", Set.of("python", "backend"));
        SEMANTIC_MAP.put("scikit-learn", Set.of("python", "machine learning"));
        SEMANTIC_MAP.put("tensorflow", Set.of("python", "deep learning", "ai"));
        SEMANTIC_MAP.put("pytorch", Set.of("python", "deep learning", "ai"));
        SEMANTIC_MAP.put("selenium", Set.of("testing", "automation", "quality assurance"));
        SEMANTIC_MAP.put("flutter", Set.of("dart", "mobile", "ios", "android"));
        SEMANTIC_MAP.put("aws", Set.of("cloud", "devops", "infrastructure"));
        SEMANTIC_MAP.put("docker", Set.of("devops", "containers", "kubernetes"));
        SEMANTIC_MAP.put("firewall", Set.of("security", "networking", "cyber security"));
        SEMANTIC_MAP.put("penetration testing", Set.of("security", "ethical hacking", "cyber security"));
        SEMANTIC_MAP.put("soc", Set.of("security", "incident response", "cyber security"));
        SEMANTIC_MAP.put("excel", Set.of("data analysis", "office", "reporting"));
    }

    public Map<String, Object> matchResumeToJob(Resume resume, Job job) {

        // Convert resume skills to set
        Set<String> resumeSkills = new HashSet<>();
        for (String s : resume.getSkills().split(",")) {
            String skill = s.trim().toLowerCase();
            if (!skill.isEmpty()) {
                resumeSkills.add(skill);
                // Expand semantically
                if (SEMANTIC_MAP.containsKey(skill)) {
                    resumeSkills.addAll(SEMANTIC_MAP.get(skill));
                }
            }
        }

        // Convert job skills to set
        Set<String> jobSkills = new HashSet<>();
        for (String s : job.getRequiredSkills().split(",")) {
            String skill = s.trim().toLowerCase();
            if (!skill.isEmpty()) {
                jobSkills.add(skill);
            }
        }

        // Find matched skills
        Set<String> matchedSkills = new HashSet<>(resumeSkills);
        matchedSkills.retainAll(jobSkills);

        // Find missing skills
        Set<String> missingSkills = new HashSet<>(jobSkills);
        missingSkills.removeAll(resumeSkills);

        // Calculate match percentage
        double matchPercentage = jobSkills.isEmpty() ? 0 : ((double) matchedSkills.size() / jobSkills.size()) * 100;

        // Experience check
        boolean experienceMatch = resume.getExperience() >= job.getMinExperience();

        // Final status
        String status = (matchPercentage >= 60 && experienceMatch)
                ? "ACCEPTED"
                : "REJECTED";

        // Response
        Map<String, Object> response = new LinkedHashMap<>();
        response.put("jobTitle", job.getTitle());
        response.put("matchedSkills", matchedSkills);
        response.put("missingSkills", missingSkills);
        response.put("matchPercentage", Math.round(matchPercentage * 100.0) / 100.0);
        response.put("experienceMatch", experienceMatch);
        response.put("status", status);

        return response;
    }
}
D *cascade08D__’ *cascade08’˜*cascade08˜∏ *cascade08∏¿*cascade08¿√ *cascade08√≈*cascade08≈∆ *cascade08∆ *cascade08 – *cascade08–⁄*cascade08⁄ﬁ *cascade08ﬁ‚*cascade08‚Û*cascade08Û• *cascade08•ß*cascade08ß± *cascade08±¬*cascade08¬Ú *cascade08ÚÙ*cascade08Ùˆ *cascade08ˆ¯*cascade08¯˛ *cascade08˛è*cascade08è» *cascade08» *cascade08 ‘ *cascade08‘Â*cascade08Â§ *cascade08§¶*cascade08¶® *cascade08®´*cascade08´∞ *cascade08∞¡*cascade08¡Ê *cascade08ÊË*cascade08ËÍ *cascade08ÍÓ*cascade08ÓÚ *cascade08ÚÉ*cascade08É∑ *cascade08∑π*cascade08π√ *cascade08√‘*cascade08‘â *cascade08âã*cascade08ãç *cascade08çé*cascade08éï *cascade08ï¶*cascade08¶ÿ *cascade08ÿ⁄*cascade08⁄‰ *cascade08‰ı*cascade08ıµ	 *cascade08µ	∑	*cascade08∑	¡	 *cascade08¡	“	*cascade08“	á
 *cascade08á
â
*cascade08â
ì
 *cascade08ì
§
*cascade08§
÷
 *cascade08÷
ÿ
*cascade08ÿ
‚
 *cascade08‚
Û
*cascade08Û
© *cascade08©´ *cascade08´± *cascade08±® *cascade08®© *cascade08©¨ *cascade08¨Ø*cascade08Ø∑ *cascade08∑º*cascade08º  *cascade08 Õ*cascade08Õ’ *cascade08’⁄*cascade08⁄¡ *cascade08"(c3493756f489a93bbe0654f5f162ba58782a7f212∫file:///c:/Users/Rathindra/Desktop/Project/Smart%20Resume%20Screening%20&%20Job%20Matching%20System/resume-screening/src/main/java/com/resume/resumescreening/service/MatchingService.java:tfile:///c:/Users/Rathindra/Desktop/Project/Smart%20Resume%20Screening%20&%20Job%20Matching%20System/resume-screening