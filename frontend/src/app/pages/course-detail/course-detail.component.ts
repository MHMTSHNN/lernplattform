import { Component, OnInit } from '@angular/core';
import { ActivatedRoute, RouterLink } from '@angular/router';
import { CommonModule } from '@angular/common';
import { CoursesService } from '../../services/courses.service';
import { ProgressService } from '../../services/progress.service';

@Component({
  selector: 'app-course-detail',
  standalone: true,
  imports: [CommonModule, RouterLink],
  templateUrl: './course-detail.component.html',
  styleUrl: './course-detail.component.css'
})
export class CourseDetailComponent implements OnInit {
  course: any = null;
  progress: any = null;
  loading = true;
  enrolled = false;
  completedLessons = new Set<number>();

  constructor(
    private route: ActivatedRoute,
    private coursesService: CoursesService,
    private progressService: ProgressService
  ) {}

  ngOnInit() {
    const slug = this.route.snapshot.paramMap.get('slug')!;
    this.coursesService.getCourse(slug).subscribe({
      next: (data) => { this.course = data; this.loading = false; this.loadProgress(); },
      error: () => { this.loading = false; }
    });
  }

  enroll() {
    this.coursesService.enroll(this.course.slug).subscribe({
      next: () => { this.enrolled = true; },
      error: (e) => { if (e.status === 200) this.enrolled = true; }
    });
  }

  loadProgress() {
    this.progressService.getCourseProgress(this.course.slug).subscribe({
      next: (data) => { this.progress = data; this.enrolled = true; },
      error: () => {}
    });
  }

  completeLesson(lessonId: number) {
    this.progressService.completeLesson(lessonId).subscribe(() => {
      this.completedLessons.add(lessonId);
      this.loadProgress();
    });
  }
}
