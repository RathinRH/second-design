êpackage com.resume.resumescreening.controller;

import com.resume.resumescreening.entity.Resume;
import com.resume.resumescreening.repository.ResumeRepository;
import com.resume.resumescreening.service.ResumeParsingService;
import org.springframework.web.bind.annotation.*;
import org.springframework.web.multipart.MultipartFile;
import java.io.IOException;

@RestController
@RequestMapping("/resumes")
@CrossOrigin("*")
public class ResumeController {

    private final ResumeRepository resumeRepository;
    private final ResumeParsingService resumeParsingService;

    public ResumeController(ResumeRepository resumeRepository, ResumeParsingService resumeParsingService) {
        this.resumeRepository = resumeRepository;
        this.resumeParsingService = resumeParsingService;
    }

    @PostMapping
    public Resume createResume(@RequestBody Resume resume) {
        return resumeRepository.save(resume);
    }

    @PostMapping("/upload")
    public Resume uploadResume(@RequestParam("file") MultipartFile file) throws IOException {
        String content = resumeParsingService.parseFile(file);
        String skills = resumeParsingService.extractSkills(content);
        int experience = resumeParsingService.extractExperience(content);

        Resume resume = new Resume();
        resume.setName(file.getOriginalFilename());
        resume.setSkills(skills);
        resume.setExperience(experience);

        return resumeRepository.save(resume);
    }
}
¤ *cascade08¤î*cascade08îž *cascade08ž±*cascade08±¸	 *cascade08¸	ƒ
*cascade08ƒ
¢ *cascade08¢¤*cascade08¤¨ *cascade08¨ª*cascade08ª« *cascade08«­*cascade08­ê *cascade08"(c3493756f489a93bbe0654f5f162ba58782a7f212¾file:///c:/Users/Rathindra/Desktop/Project/Smart%20Resume%20Screening%20&%20Job%20Matching%20System/resume-screening/src/main/java/com/resume/resumescreening/controller/ResumeController.java:tfile:///c:/Users/Rathindra/Desktop/Project/Smart%20Resume%20Screening%20&%20Job%20Matching%20System/resume-screening