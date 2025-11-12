import pygame
pygame.init()

tela = pygame.display.set_mode((800, 600))
clock = pygame.time.Clock()


player = pygame.Rect(100, 100, 50, 50)
inimigo = pygame.Rect(300, 100, 50, 50)

vel = 5

rodando = True
while rodando:
	for evento in pygame.event.get():
		if evento.type == pygame.QUIT:
			rodando = False


	# mover o player
	teclas = pygame.key.get_pressed()
	if teclas[pygame.K_w]:
		player.y -= vel
	if teclas[pygame.K_s]:
		player.y += vel
	if teclas[pygame.K_a]:
		player.x -= vel
	if teclas[pygame.K_d]:
		player.x += vel

	# detecta colisao
	colidiu = player.colliderect(inimigo)

	# desenha
	tela.fill((0,0,0))


	# se colidir -  pintar o inimigo de vermelho
	if colidiu:
		pygame.draw.rect(tela, (255, 0, 0), inimigo)
	else:
		pygame.draw.rect(tela, (0, 0, 255), inimigo)

	pygame.draw.rect(tela, (0, 0, 255), player)

	pygame.display.update()
	clock.tick(60)


pygame.quit()
