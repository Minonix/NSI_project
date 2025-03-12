import { Component, Input } from '@angular/core';
import { NgForm } from '@angular/forms';
import { CommonModule } from '@angular/common';
import { WinCreationGameService } from './win-creation-game.service';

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

  constructor(private winCreationGameService: WinCreationGameService) {}

  closeModal() {
    this.isVisible = false;
  }

  onCreateGame(form: NgForm) {
    if (form.valid) {
      this.isTransparent = true; // Bascule la transparence si le formulaire est valide
    } else {
      alert('Veuillez remplir tous les champs requis.'); // Alerte si le formulaire n'est pas valide
    }
  }

  createGame() {
    console.log('Nom de la partie:', this.gameTheme);
    console.log('Pseudo:', this.gameName);
    // Ajoutez ici la logique pour créer la partie
  }
}