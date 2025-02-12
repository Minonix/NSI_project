import { Component, Input } from '@angular/core';
import { CommonModule } from '@angular/common';
import { InitGameService } from './init-game.service';

@Component({
  selector: 'app-init-game',
  standalone: true,
  imports: [CommonModule],
  templateUrl: './init-game.component.html',
  styleUrls: ['./init-game.component.scss']
})
export class InitGameComponent {
  @Input() isVisible: boolean = false;
  @Input() content: string = '';

  constructor(private initGameService: InitGameService) {}

  closeModal() {
    this.initGameService.hide();
  }
}