import { Component, OnInit } from '@angular/core';
import { RouterLink } from '@angular/router';
import { CommonModule } from '@angular/common';
import { FormsModule } from '@angular/forms';
import { CoursesService } from '../../services/courses.service';

@Component({
  selector: 'app-courses',
  standalone: true,
  imports: [RouterLink, CommonModule, FormsModule],
  templateUrl: './courses.component.html',
  styleUrl: './courses.component.css'
})
export class CoursesComponent implements OnInit {
  courses: any[] = [];
  categories: any[] = [];
  loading = true;
  searchTerm = '';
  selectedCategory = '';

  constructor(private coursesService: CoursesService) {}

  ngOnInit() {
    this.loadCategories();
    this.loadCourses();
  }

  loadCategories() {
    this.coursesService.getCategories().subscribe(
      (data: any) => this.categories = Array.isArray(data) ? data : (data.results || [])
    );
  }

  loadCourses() {
    this.loading = true;
    const params: any = {};
    if (this.searchTerm) params['search'] = this.searchTerm;
    if (this.selectedCategory) params['category'] = this.selectedCategory;
    this.coursesService.getCourses(params).subscribe({
      next: (data: any) => {
        this.courses = Array.isArray(data) ? data : (data.results || []);
        this.loading = false;
      },
      error: () => { this.loading = false; }
    });
  }

  getLevelLabel(level: string) {
    const map: any = { beginner: 'Anfänger', intermediate: 'Mittelstufe', advanced: 'Fortgeschritten' };
    return map[level] || level;
  }
}