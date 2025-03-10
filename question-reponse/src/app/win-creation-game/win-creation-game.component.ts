import { Component, Input } from '@angular/core';
import { CommonModule } from '@angular/common';
import { WinCreationGameService } from './win-creation-game.service';

@Component({
  selector: 'app-win-creation-game',
  standalone: true,  
  imports: [CommonModule],
  templateUrl: './win-creation-game.component.html',
  styleUrls: ['./win-creation-game.component.css']
})
export class WinCreationGameComponent {
  @Input() isVisible: boolean = true;
  @Input() gameTheme = '';
  isTransparent = false; // Nouvelle propriété
  invTransparent = false; // Nouvelle propriété

  constructor(private WinCreationGameService: WinCreationGameService) {}

  closeModal() {
    this.isVisible = false;
  }

  createGame() {
    console.log('Nom de la partie:', this.gameTheme);
    // Ajoutez ici la logique pour créer la partie
    
  }

  openWaitGame() {
    // Logique pour ouvrir la fenêtre d'attente
  }

  toggleTransparency() {
    this.isTransparent = !this.isTransparent; // Inverse l'état de transparence
  }

  toggleInvTransparency() {
    this.invTransparent = !this.invTransparent; // Inverse l'état de transparence
  }
}