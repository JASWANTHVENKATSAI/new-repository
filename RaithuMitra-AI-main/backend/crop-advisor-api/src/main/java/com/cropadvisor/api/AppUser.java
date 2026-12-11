package com.cropadvisor.api;

import jakarta.persistence.*;
import java.time.Instant;

@Entity
@Table(name = "users")
public class AppUser {
  @Id
  @GeneratedValue(strategy = GenerationType.IDENTITY)
  public Long id;

  @Column(nullable = false)
  public String fullName;

  @Column(nullable = false, unique = true)
  public String email;

  @Column(nullable = false)
  public String passwordHash;

  @Column(nullable = false)
  public String role = "FARMER";

  @Column(length = 80)
  public String district = "Guntur";

  @Column(length = 20)
  public String phone;

  @Lob
  @Column(columnDefinition = "LONGTEXT")
  public String avatarUrl;

  @Column(nullable = false)
  public Instant createdAt = Instant.now();
}
