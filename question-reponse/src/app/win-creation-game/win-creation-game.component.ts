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

  constructor(private WinCreationGameService: WinCreationGameService) {}

  closeModal() {
    this.WinCreationGameService.hide();
  }
}

