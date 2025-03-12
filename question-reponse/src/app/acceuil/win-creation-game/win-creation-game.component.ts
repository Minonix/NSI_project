import { Component, Input } from '@angular/core';
import { CommonModule } from '@angular/common';
import { WinCreationGameService } from './win-creation-game.service';
import { Router } from '@angular/router'; // Ajoutez cette ligne

@Component({
  selector: 'app-win-creation-game',
  standalone: true,
  imports: [CommonModule],
  templateUrl: './win-creation-game.component.html', // Vérifiez ce chemin
  styleUrls: ['./win-creation-game.component.scss'] // Assurez-vous que le chemin est correct
})
export class WinCreationGameComponent {
  @Input() isVisible: boolean = true;
  @Input() gameTheme = '';
  @Input() gameName = '';
  isTransparent = false;

  // Si vous utilisez le service, décommentez la ligne suivante
  constructor(private winCreationGameService: WinCreationGameService, private router: Router) {} // Modifiez cette ligne

  closeModal() {
    this.isVisible = false;
  }

  createGame() {
    console.log('Nom de la partie:', this.gameTheme);
    console.log('Pseudo:', this.gameName);
    // Ajoutez ici la logique pour créer la partie

    // Redirection vers une autre page
    this.router.navigate(['../../game-page/', { theme: this.gameTheme, name: this.gameName }]);
  }
}
