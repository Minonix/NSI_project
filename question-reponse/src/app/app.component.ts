import { Component } from '@angular/core';
import { InitGameService } from './init-game/init-game.service';
import { InitGameComponent } from './init-game/init-game.component';
import { CommonModule } from '@angular/common';

@Component({
  selector: 'app-root',
  standalone: true,
  imports: [CommonModule, InitGameComponent],
  templateUrl: './app.component.html',
  styleUrls: ['./app.component.scss']
})
export class AppComponent {
  isModalVisible: boolean = false;
  modalContent: string = '';

  constructor(private initGameService: InitGameService) {
    this.initGameService.isVisible$.subscribe(visible => this.isModalVisible = visible);
    this.initGameService.content$.subscribe(content => this.modalContent = content);
  }

  openModal(content: string) {
    this.initGameService.show(content);
  }
}