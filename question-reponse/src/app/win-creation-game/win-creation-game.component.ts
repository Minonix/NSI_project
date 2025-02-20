import { Component, Input } from '@angular/core';
import { CommonModule } from '@angular/common';
import { WinCreationGameService } from './win-creation-game.service';

@Component({
  selector: 'app-win-creation-game',
  standalone: true,  
  imports: [CommonModule],
  templateUrl: './win-creation-game.component.html',
  styleUrl: './win-creation-game.component.scss'
})
export class WinCreationGameComponent {
  @Input() isVisible: boolean = false;
  @Input() gameTheme = '';

  constructor(private WinCreationGameService: WinCreationGameService) {}

  closeModal() {
    this.WinCreationGameService.hide();
  }

  createGame() {
    console.log('Nom de la partie:', this.gameTheme);
    // Ajoutez ici la logique pour créer la partie
  }
}

