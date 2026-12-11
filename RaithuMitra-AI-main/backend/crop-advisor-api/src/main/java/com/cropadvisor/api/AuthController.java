package com.cropadvisor.api;

import jakarta.validation.Valid;
import jakarta.validation.constraints.*;
import java.util.LinkedHashMap;
import java.util.Map;
import org.springframework.http.HttpStatus;
import org.springframework.security.core.Authentication;
import org.springframework.security.crypto.password.PasswordEncoder;
import org.springframework.web.bind.annotation.*;
import org.springframework.web.server.ResponseStatusException;

@RestController
@RequestMapping("/api/auth")
public class AuthController {
  private final UserRepository users;
  private final PasswordEncoder encoder;
  private final JwtService jwt;

  AuthController(UserRepository users, PasswordEncoder encoder, JwtService jwt) {
    this.users = users;
    this.encoder = encoder;
    this.jwt = jwt;
  }

  record AuthRequest(@NotBlank @Size(max = 80) String fullName, @NotBlank @Email String email, @NotBlank @Size(min = 8, max = 72) String password) {}
  record LoginRequest(@NotBlank @Email String email, @NotBlank String password) {}
  record ProfileUpdateRequest(@NotBlank @Size(max = 80) String fullName, String district, String phone, String avatarUrl, String newPassword) {}

  @PostMapping("/register")
  @ResponseStatus(HttpStatus.CREATED)
  Map<String, Object> register(@Valid @RequestBody AuthRequest request) {
    String email = request.email().trim().toLowerCase();
    if (users.findByEmail(email).isPresent()) {
      throw new ResponseStatusException(HttpStatus.CONFLICT, "Email is already registered. Please sign in.");
    }
    AppUser user = new AppUser();
    user.fullName = request.fullName().trim();
    user.email = email;
    user.passwordHash = encoder.encode(request.password());
    users.save(user);
    return response(user);
  }

  @PostMapping("/login")
  Map<String, Object> login(@Valid @RequestBody LoginRequest request) {
    AppUser user = users.findByEmail(request.email().trim().toLowerCase())
        .orElseThrow(() -> new ResponseStatusException(HttpStatus.UNAUTHORIZED, "Invalid email or password"));
    if (!encoder.matches(request.password(), user.passwordHash)) {
      throw new ResponseStatusException(HttpStatus.UNAUTHORIZED, "Invalid email or password");
    }
    return response(user);
  }

  @GetMapping("/me")
  Map<String, Object> me(Authentication authentication) {
    return profile(current(authentication));
  }

  @PutMapping("/profile")
  Map<String, Object> updateProfile(@Valid @RequestBody ProfileUpdateRequest request, Authentication authentication) {
    AppUser user = current(authentication);
    user.fullName = request.fullName().trim();
    if (request.district() != null) user.district = request.district().trim();
    if (request.phone() != null) user.phone = request.phone().trim();
    if (request.avatarUrl() != null) user.avatarUrl = request.avatarUrl();
    if (request.newPassword() != null && request.newPassword().length() >= 8) {
      user.passwordHash = encoder.encode(request.newPassword());
    }
    users.save(user);
    return profile(user);
  }

  private Map<String, Object> response(AppUser user) {
    Map<String, Object> map = new LinkedHashMap<>();
    map.put("accessToken", jwt.create(user));
    map.put("user", profile(user));
    return map;
  }

  private Map<String, Object> profile(AppUser user) {
    Map<String, Object> map = new LinkedHashMap<>();
    map.put("id", user.id);
    map.put("fullName", user.fullName);
    map.put("email", user.email);
    map.put("role", user.role);
    map.put("district", user.district != null ? user.district : "Guntur");
    map.put("phone", user.phone != null ? user.phone : "");
    map.put("avatarUrl", user.avatarUrl);
    return map;
  }

  private AppUser current(Authentication auth) {
    if (auth == null || auth.getName() == null) {
      throw new ResponseStatusException(HttpStatus.UNAUTHORIZED, "Not authenticated");
    }
    return users.findByEmail(auth.getName())
        .orElseThrow(() -> new ResponseStatusException(HttpStatus.UNAUTHORIZED));
  }
}
