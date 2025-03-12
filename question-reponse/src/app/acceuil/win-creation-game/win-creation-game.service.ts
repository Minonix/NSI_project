import { Injectable } from '@angular/core';
import { BehaviorSubject } from 'rxjs';

@Injectable({
  providedIn: 'root'
})
export class WinCreationGameService {
  private visibility = new BehaviorSubject<boolean>(false);

  isVisible$ = this.visibility.asObservable();

  show() {
    this.visibility.next(true);
  }

  hide() {
    this.visibility.next(false);
  }
}