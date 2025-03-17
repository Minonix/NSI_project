import { Component, Input } from '@angular/core';
import { CommonModule } from '@angular/common';
import { FormsModule } from '@angular/forms';
import { WinCreationGameService } from './win-creation-game.service';
import { Router } from '@angular/router';
import { InitGameService } from '../init-game/init-game.service';

@Component({
  selector: 'app-win-creation-game',
  standalone: true,
  imports: [CommonModule, FormsModule],
  templateUrl: './win-creation-game.component.html',
  styleUrls: ['./win-creation-game.component.scss']
})
export class WinCreationGameComponent {
  @Input() isVisible: boolean = true;
  @Input() gameTheme = '';
  @Input() gameName = '';
  isTransparent = false;

  constructor(private winCreationGameService: WinCreationGameService, private initGameService: InitGameService, private router: Router) {}

  closeModal() {
    this.isVisible = false;
  }

  createGame() {
    this.initGameService.createGame(this.gameTheme, this.gameName).subscribe(response => {
      console.log('Partie créée:', response);
      this.router.navigate(['game-page', { theme: this.gameTheme, name: this.gameName }]);
    });
  }
}
