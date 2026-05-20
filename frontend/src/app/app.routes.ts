import { Routes } from '@angular/router';
import { inject } from '@angular/core';
import { AuthService } from './services/auth.service';
import { Router } from '@angular/router';

const authGuard = () => {
  const auth = inject(AuthService);
  const router = inject(Router);
  if (auth.isLoggedIn()) return true;
  return router.createUrlTree(['/login']);
};

export const routes: Routes = [
  { path: '', redirectTo: 'courses', pathMatch: 'full' },
  { path: 'login', loadComponent: () => import('./pages/login/login.component').then(m => m.LoginComponent) },
  { path: 'courses', loadComponent: () => import('./pages/courses/courses.component').then(m => m.CoursesComponent), canActivate: [authGuard] },
  { path: 'courses/create', loadComponent: () => import('./pages/course-create/course-create.component').then(m => m.CourseCreateComponent), canActivate: [authGuard] },
  { path: 'courses/:slug', loadComponent: () => import('./pages/course-detail/course-detail.component').then(m => m.CourseDetailComponent), canActivate: [authGuard] },
  { path: 'quiz/:id', loadComponent: () => import('./pages/quiz/quiz.component').then(m => m.QuizComponent), canActivate: [authGuard] },
  { path: '**', redirectTo: 'courses' }
];
