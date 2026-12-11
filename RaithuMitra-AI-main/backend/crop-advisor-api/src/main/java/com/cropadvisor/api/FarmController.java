package com.cropadvisor.api;

import jakarta.validation.Valid;
import jakarta.validation.constraints.*;
import java.util.*;
import org.springframework.http.HttpStatus;
import org.springframework.security.core.Authentication;
import org.springframework.web.bind.annotation.*;
import org.springframework.web.server.ResponseStatusException;

@RestController @RequestMapping("/api/farms")
public class FarmController {
  private final FarmRepository farms; private final UserRepository users;
  FarmController(FarmRepository farms, UserRepository users) { this.farms = farms; this.users = users; }
  record FarmRequest(@NotBlank @Size(max=80) String name, @Size(max=80) String district, @DecimalMin("-90") @DecimalMax("90") Double latitude, @DecimalMin("-180") @DecimalMax("180") Double longitude, @Positive Double areaAcres, @Size(max=40) String irrigationType) {}
  @GetMapping List<Farm> list(Authentication auth) { return farms.findByUserIdOrderByCreatedAtDesc(user(auth).id); }
  @PostMapping @ResponseStatus(HttpStatus.CREATED) Farm create(@Valid @RequestBody FarmRequest request, Authentication auth) { Farm farm = new Farm(); apply(farm, request); farm.user = user(auth); return farms.save(farm); }
  @PutMapping("/{id}") Farm update(@PathVariable Long id, @Valid @RequestBody FarmRequest request, Authentication auth) { Farm farm = owned(id, auth); apply(farm, request); return farms.save(farm); }
  @DeleteMapping("/{id}") @ResponseStatus(HttpStatus.NO_CONTENT) void delete(@PathVariable Long id, Authentication auth) { farms.delete(owned(id, auth)); }
  private void apply(Farm farm, FarmRequest r) { farm.name=r.name().trim(); farm.district=r.district(); farm.latitude=r.latitude(); farm.longitude=r.longitude(); farm.areaAcres=r.areaAcres(); farm.irrigationType=r.irrigationType(); }
  private AppUser user(Authentication auth) { return users.findByEmail(auth.getName()).orElseThrow(() -> new ResponseStatusException(HttpStatus.UNAUTHORIZED)); }
  private Farm owned(Long id, Authentication auth) { Farm farm = farms.findById(id).orElseThrow(() -> new ResponseStatusException(HttpStatus.NOT_FOUND, "Farm not found")); if (!farm.user.id.equals(user(auth).id)) throw new ResponseStatusException(HttpStatus.FORBIDDEN); return farm; }
}
