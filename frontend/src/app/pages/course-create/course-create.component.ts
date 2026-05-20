import { Component, OnInit } from '@angular/core';
import { Router, RouterLink } from '@angular/router';
import { CommonModule } from '@angular/common';
import { FormsModule } from '@angular/forms';
import { CoursesService } from '../../services/courses.service';

@Component({
  selector: 'app-course-create',
  standalone: true,
  imports: [CommonModule, FormsModule, RouterLink],
  templateUrl: './course-create.component.html',
  styleUrl: './course-create.component.css'
})
export class CourseCreateComponent implements OnInit {
  categories: any[] = [];
  loading = false;
  error = '';
  success = false;

  form = {
    title: '',
    slug: '',
    description: '',
    category: '',
    level: 'beginner',
    is_published: true
  };

  constructor(private coursesService: CoursesService, private router: Router) {}

  ngOnInit() {
    this.coursesService.getCategories().subscribe(
      (data: any) => this.categories = Array.isArray(data) ? data : (data.results || [])
    );
  }

  generateSlug() {
    this.form.slug = this.form.title
      .toLowerCase()
      .replace(/ü/g, 'u').replace(/ö/g, 'o').replace(/ş/g, 's')
      .replace(/ı/g, 'i').replace(/ğ/g, 'g').replace(/ç/g, 'c')
      .replace(/[^a-z0-9]+/g, '-')
      .replace(/^-|-$/g, '');
  }

  submit() {
    this.loading = true;
    this.error = '';
    this.coursesService.createCourse(this.form).subscribe({
      next: (data: any) => {
        this.loading = false;
        this.success = true;
        setTimeout(() => this.router.navigate(['/courses', data.slug]), 1500);
      },
      error: (e) => {
        this.loading = false;
        this.error = JSON.stringify(e.error);
      }
    });
  }
}
