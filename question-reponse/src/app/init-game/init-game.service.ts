import { Injectable } from '@angular/core';
import { BehaviorSubject } from 'rxjs';

@Injectable({
  providedIn: 'root'
})
export class InitGameService {
  private visibility = new BehaviorSubject<boolean>(false);
  private content = new BehaviorSubject<string>('');

  isVisible$ = this.visibility.asObservable();
  content$ = this.content.asObservable();

  show(content: string) {
    this.content.next(content);
    this.visibility.next(true);
  }

  hide() {
    this.visibility.next(false);
  }
}