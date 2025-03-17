import { Component, Input } from '@angular/core';
import { CommonModule } from '@angular/common';
import { FormsModule } from '@angular/forms'; // Importez FormsModule
import { WinCreationGameService } from './win-creation-game.service';
import { Router } from '@angular/router';

@Component({
  selector: 'app-win-creation-game',
  standalone: true,
  imports: [CommonModule, FormsModule], // Ajoutez FormsModule ici
  templateUrl: './win-creation-game.component.html',
  styleUrls: ['./win-creation-game.component.scss']
})
export class WinCreationGameComponent {
  @Input() isVisible: boolean = true;
  @Input() gameTheme = '';
  @Input() gameName = '';
  isTransparent = false;

  constructor(private winCreationGameService: WinCreationGameService, private router: Router) {}

  closeModal() {
    this.isVisible = false;
  }

  createGame() {
    console.log('Nom de la partie:', this.gameTheme);
    console.log('Pseudo:', this.gameName);
    // Ajoutez ici la logique pour créer la partie

    // Redirection vers une autre page
    this.router.navigate(['game-page', { theme: this.gameTheme, name: this.gameName }]);
  }
}
