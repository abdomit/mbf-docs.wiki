(Table of Content only works with Gitlab)

[ToC]

# Sandbox

## Links

Regles:
* ne pas mettre l'extension `.md`
* ne pas utiliser `[[...]]` (pourquoi ?)
* ne pas donner deux fois le meme nom de fichier (meme dans des dossiers differents)
* pas d'espaces et de majuscules dans les noms de fichiers

[Google](https://www.google.fr)

[link](../home)  

[link](./Bringing up MBF)  
[link](./Bringing-up-MBF)  
[[./Bringing up MBF]]  
[[/home/Bringing up MBF]]  
[[Bringing up MBF]]  
[[Bringing-up-MBF]]  
[[Bringing up MBF.md]]  
[[Bringing-up-MBF.md]]

[[home/Bringing up MBF]]  
[[home/Bringing-up-MBF]]  
[[home/Bringing up MBF.md]]  
[[home/Bringing-up-MBF.md]]

[[Setting up EDM]]  
[[Setting up EDM.md]]  
[[Setting-up-EDM]]  
[[Bringing up MBF/Setting up EDM]]  
[[Bringing up MBF/Setting up EDM.md]]  
[[Bringing-up-MBF/Setting-up-EDM]]

[dum](dum)  
[dummydir/dum](dummydir/dum)  
[./dummydir/dum](./dummydir/dum)  
[/home/dummydir/dum](/home/dummydir/dum)  
[home/dummydir/dum](home/dummydir/dum)  

Working on Gitlab:  
[[Toto|home/Bringing up MBF]]  
[[Yoyo|/home/Bringing up MBF]]  
[[Titi|home/Bringing up MBF/Setting up EDM]]  
[Tata](./Bringing up MBF)  

Working on Github:  
[link](./Bringing-up-MBF)  
[[Bringing-up-MBF]]  
[[Setting up EDM]]  
[[Setting-up-EDM]]  

## LaTeX

### Inline formula

The area of a circle is $A = \pi r^2$.

### Block formula

$$
E = mc^2
$$

Or like this (only Github):

\[
E = mc^2
\]

## HTML section

<details>
<summary>Database configuration</summary>

| Parameter | Value |
|---|---|
| Host | localhost |
| Port | 5432 |
| Database | mydb |

</details>

## Nested table

<table>
  <thead>
    <tr>
      <th>Component</th>
      <th>Configuration</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>Database</td>
      <td>
        <table>
          <thead>
            <tr>
              <th>Parameter</th>
              <th>Value</th>
            </tr>
          </thead>
          <tbody>
            <tr>
              <td>Host</td>
              <td>localhost</td>
            </tr>
            <tr>
              <td>Port</td>
              <td>5432</td>
            </tr>
          </tbody>
        </table>
      </td>
    </tr>
  </tbody>
</table>

