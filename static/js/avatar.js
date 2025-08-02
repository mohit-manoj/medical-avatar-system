// Medical Avatar System - Avatar Visualization
class AvatarRenderer {
    constructor(container) {
        this.container = container;
        this.scene = null;
        this.camera = null;
        this.renderer = null;
        this.avatar = null;
        this.currentEffects = [];
        
        this.init();
    }
    
    init() {
        // Initialize Three.js scene
        this.scene = new THREE.Scene();
        this.camera = new THREE.PerspectiveCamera(75, this.container.clientWidth / this.container.clientHeight, 0.1, 1000);
        this.renderer = new THREE.WebGLRenderer({ antialias: true, alpha: true });
        
        this.renderer.setSize(this.container.clientWidth, this.container.clientHeight);
        this.renderer.setClearColor(0x000000, 0);
        this.container.appendChild(this.renderer.domElement);
        
        // Add lights
        this.addLights();
        
        // Create basic avatar
        this.createAvatar();
        
        // Position camera
        this.camera.position.z = 5;
        
        // Start render loop
        this.animate();
        
        // Handle window resize
        window.addEventListener('resize', () => this.onWindowResize());
    }
    
    addLights() {
        // Ambient light
        const ambientLight = new THREE.AmbientLight(0x404040, 0.6);
        this.scene.add(ambientLight);
        
        // Directional light
        const directionalLight = new THREE.DirectionalLight(0xffffff, 0.8);
        directionalLight.position.set(1, 1, 1);
        this.scene.add(directionalLight);
        
        // Point light for better illumination
        const pointLight = new THREE.PointLight(0xffffff, 0.5);
        pointLight.position.set(-1, 1, 1);
        this.scene.add(pointLight);
    }
    
    createAvatar() {
        // Create a simplified human figure using basic geometries
        const avatarGroup = new THREE.Group();
        
        // Head
        const headGeometry = new THREE.SphereGeometry(0.3, 32, 32);
        const headMaterial = new THREE.MeshLambertMaterial({ color: 0xfdbcb4 });
        const head = new THREE.Mesh(headGeometry, headMaterial);
        head.position.y = 1.5;
        head.userData = { bodyPart: 'head', area: 'neurological' };
        avatarGroup.add(head);
        
        // Body (torso)
        const bodyGeometry = new THREE.CylinderGeometry(0.4, 0.5, 1.2, 32);
        const bodyMaterial = new THREE.MeshLambertMaterial({ color: 0x4a90e2 });
        const body = new THREE.Mesh(bodyGeometry, bodyMaterial);
        body.position.y = 0.4;
        body.userData = { bodyPart: 'torso', area: 'cardiovascular' };
        avatarGroup.add(body);
        
        // Arms
        const armGeometry = new THREE.CylinderGeometry(0.08, 0.1, 0.8, 16);
        const armMaterial = new THREE.MeshLambertMaterial({ color: 0xfdbcb4 });
        
        const leftArm = new THREE.Mesh(armGeometry, armMaterial);
        leftArm.position.set(-0.6, 0.6, 0);
        leftArm.rotation.z = Math.PI / 6;
        leftArm.userData = { bodyPart: 'arm', area: 'musculoskeletal' };
        avatarGroup.add(leftArm);
        
        const rightArm = new THREE.Mesh(armGeometry, armMaterial);
        rightArm.position.set(0.6, 0.6, 0);
        rightArm.rotation.z = -Math.PI / 6;
        rightArm.userData = { bodyPart: 'arm', area: 'musculoskeletal' };
        avatarGroup.add(rightArm);
        
        // Legs
        const legGeometry = new THREE.CylinderGeometry(0.1, 0.12, 1, 16);
        const legMaterial = new THREE.MeshLambertMaterial({ color: 0x2c3e50 });
        
        const leftLeg = new THREE.Mesh(legGeometry, legMaterial);
        leftLeg.position.set(-0.2, -0.7, 0);
        leftLeg.userData = { bodyPart: 'leg', area: 'musculoskeletal' };
        avatarGroup.add(leftLeg);
        
        const rightLeg = new THREE.Mesh(legGeometry, legMaterial);
        rightLeg.position.set(0.2, -0.7, 0);
        rightLeg.userData = { bodyPart: 'leg', area: 'musculoskeletal' };
        avatarGroup.add(rightLeg);
        
        // Add additional body parts for more detailed visualization
        
        // Heart area (inside torso)
        const heartGeometry = new THREE.SphereGeometry(0.1, 16, 16);
        const heartMaterial = new THREE.MeshLambertMaterial({ color: 0xff6b6b, transparent: true, opacity: 0.7 });
        const heart = new THREE.Mesh(heartGeometry, heartMaterial);
        heart.position.set(-0.1, 0.6, 0.2);
        heart.userData = { bodyPart: 'heart', area: 'cardiovascular' };
        avatarGroup.add(heart);
        
        // Stomach area
        const stomachGeometry = new THREE.SphereGeometry(0.15, 16, 16);
        const stomachMaterial = new THREE.MeshLambertMaterial({ color: 0xffa726, transparent: true, opacity: 0.6 });
        const stomach = new THREE.Mesh(stomachGeometry, stomachMaterial);
        stomach.position.set(0, 0.2, 0.3);
        stomach.userData = { bodyPart: 'stomach', area: 'digestive' };
        avatarGroup.add(stomach);
        
        this.avatar = avatarGroup;
        this.scene.add(avatarGroup);
    }
    
    updateAvatarWithState(avatarState) {
        if (!this.avatar) return;
        
        // Clear existing effects
        this.clearEffects();
        
        // Apply visual effects based on conditions
        if (avatarState.visual_effects) {
            avatarState.visual_effects.forEach(effect => {
                this.applyVisualEffect(effect);
            });
        }
        
        // Update avatar based on overall health
        this.updateAvatarHealth(avatarState.overall_health);
    }
    
    applyVisualEffect(effect) {
        const { area, color, intensity, animation } = effect;
        
        // Find body parts that match the affected area
        this.avatar.children.forEach(child => {
            if (child.userData.area === area) {
                // Apply color effect
                const originalColor = child.material.color.clone();
                const effectColor = new THREE.Color(color);
                
                // Blend colors based on intensity
                child.material.color.lerp(effectColor, intensity * 0.5);
                
                // Apply animation if specified
                if (animation === 'pulse') {
                    this.addPulseAnimation(child, intensity);
                } else if (animation === 'glow') {
                    this.addGlowEffect(child, color, intensity);
                }
                
                // Store effect for cleanup
                this.currentEffects.push({
                    mesh: child,
                    originalColor: originalColor,
                    effect: effect
                });
            }
        });
    }
    
    addPulseAnimation(mesh, intensity) {
        const originalScale = mesh.scale.clone();
        const pulseAmount = 1 + (intensity * 0.2);
        
        const animate = () => {
            const time = Date.now() * 0.005;
            const scale = originalScale.x + Math.sin(time) * intensity * 0.1;
            mesh.scale.setScalar(scale);
        };
        
        // Store animation function for cleanup
        mesh.userData.animation = animate;
    }
    
    addGlowEffect(mesh, color, intensity) {
        // Create glow using emissive material property
        mesh.material.emissive = new THREE.Color(color);
        mesh.material.emissiveIntensity = intensity * 0.3;
    }
    
    updateAvatarHealth(healthScore) {
        if (!this.avatar) return;
        
        // Update overall avatar appearance based on health score
        const healthRatio = healthScore / 100;
        
        // Adjust lighting based on health
        const ambientLight = this.scene.children.find(child => child instanceof THREE.AmbientLight);
        if (ambientLight) {
            ambientLight.intensity = 0.4 + (healthRatio * 0.4);
        }
        
        // Adjust posture based on health (simple implementation)
        this.avatar.rotation.x = (1 - healthRatio) * 0.1;
    }
    
    clearEffects() {
        // Remove all current effects
        this.currentEffects.forEach(({ mesh, originalColor }) => {
            mesh.material.color.copy(originalColor);
            mesh.material.emissive.setHex(0x000000);
            mesh.material.emissiveIntensity = 0;
            mesh.scale.set(1, 1, 1);
            
            // Remove animations
            if (mesh.userData.animation) {
                delete mesh.userData.animation;
            }
        });
        
        this.currentEffects = [];
    }
    
    rotateAvatar(direction) {
        if (!this.avatar) return;
        
        const rotationAmount = Math.PI / 4;
        const targetRotation = direction === 'left' ? 
            this.avatar.rotation.y + rotationAmount : 
            this.avatar.rotation.y - rotationAmount;
        
        // Smooth rotation animation
        const startRotation = this.avatar.rotation.y;
        const duration = 500; // ms
        const startTime = Date.now();
        
        const animate = () => {
            const elapsed = Date.now() - startTime;
            const progress = Math.min(elapsed / duration, 1);
            
            // Ease out animation
            const easeProgress = 1 - Math.pow(1 - progress, 3);
            
            this.avatar.rotation.y = startRotation + (targetRotation - startRotation) * easeProgress;
            
            if (progress < 1) {
                requestAnimationFrame(animate);
            }
        };
        
        animate();
    }
    
    resetView() {
        if (!this.avatar) return;
        
        // Reset avatar rotation and camera position
        this.avatar.rotation.set(0, 0, 0);
        this.camera.position.set(0, 0, 5);
        this.camera.lookAt(0, 0, 0);
    }
    
    animate() {
        requestAnimationFrame(() => this.animate());
        
        // Execute any active animations
        if (this.avatar) {
            this.avatar.children.forEach(child => {
                if (child.userData.animation) {
                    child.userData.animation();
                }
            });
        }
        
        this.renderer.render(this.scene, this.camera);
    }
    
    onWindowResize() {
        const width = this.container.clientWidth;
        const height = this.container.clientHeight;
        
        this.camera.aspect = width / height;
        this.camera.updateProjectionMatrix();
        
        this.renderer.setSize(width, height);
    }
    
    dispose() {
        // Clean up Three.js resources
        if (this.renderer) {
            this.renderer.dispose();
        }
        
        // Remove event listeners
        window.removeEventListener('resize', this.onWindowResize);
    }
}

// Global avatar renderer instance
let avatarRenderer = null;

// Initialize avatar
function initializeAvatar(avatarState) {
    const avatarContainer = document.getElementById('avatar3d');
    if (avatarContainer) {
        // Remove placeholder
        avatarContainer.innerHTML = '';
        
        // Create avatar renderer
        avatarRenderer = new AvatarRenderer(avatarContainer);
        
        // Apply initial state
        if (avatarState) {
            avatarRenderer.updateAvatarWithState(avatarState);
        }
    }
}

// Avatar control functions
function rotateAvatar(direction) {
    if (avatarRenderer) {
        avatarRenderer.rotateAvatar(direction);
    }
}

function resetAvatarView() {
    if (avatarRenderer) {
        avatarRenderer.resetView();
    }
}

function updateAvatarState(newState) {
    if (avatarRenderer) {
        avatarRenderer.updateAvatarWithState(newState);
    }
}

function updateAvatarWithEffects(effects) {
    if (avatarRenderer && effects.visual_changes) {
        // Apply medicine effects to avatar
        effects.visual_changes.forEach(change => {
            avatarRenderer.applyVisualEffect({
                area: change.area,
                color: change.color,
                intensity: change.intensity,
                animation: change.type === 'side_effect' ? 'pulse' : 'glow'
            });
        });
    }
}

function displayEffectsTimeline(timeline) {
    const timelineContainer = document.querySelector('.timeline-container');
    if (!timelineContainer || !timeline) return;
    
    timelineContainer.innerHTML = timeline.map(item => `
        <div class="timeline-item">
            <div class="timeline-time">${item.time}h</div>
            <div class="timeline-description">${item.description}</div>
            <div class="timeline-effects">
                ${item.effects.map(effect => `<span class="timeline-effect">${effect}</span>`).join('')}
            </div>
        </div>
    `).join('');
}

// Export functions for global use
window.initializeAvatar = initializeAvatar;
window.rotateAvatar = rotateAvatar;
window.resetAvatarView = resetAvatarView;
window.updateAvatarState = updateAvatarState;
window.updateAvatarWithEffects = updateAvatarWithEffects;
window.displayEffectsTimeline = displayEffectsTimeline;