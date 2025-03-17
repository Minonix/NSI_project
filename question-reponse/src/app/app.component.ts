import { WinCreationGameComponent } from './acceuil/win-creation-game/win-creation-game.component';
import { WinCreationGameService } from './acceuil/win-creation-game/win-creation-game.service';
import { Component } from '@angular/core';
import { CommonModule } from '@angular/common';

@Component({
  selector: 'app-root',
  standalone: true,
  imports: [CommonModule, WinCreationGameComponent],
  templateUrl: './app.component.html',
  styleUrls: ['./app.component.scss']
})
export class AppComponent {
  isModalVisible: boolean = false;
  modalContent: string = '';

  constructor(private WinCreationGameService: WinCreationGameService) {
    this.WinCreationGameService.isVisible$.subscribe(visible => this.isModalVisible = visible);
  }

  openModalCreationGame() {
    this.WinCreationGameService.show();
  }
}
